"""Dựng 1 tập từ story.json: giọng đọc (VieNeu-TTS) → thời lượng cảnh theo giọng thật → miệng theo âm lượng → sub → MP4.

  python make_episode.py tts    <thư mục tập>      # đọc từng câu (cache theo nội dung câu)
  python make_episode.py build  <thư mục tập>      # narration.wav + project.json + subs.json + subs.srt
  python make_episode.py render <thư mục tập> [--preview]   # MP4 (preview = 960px, 24 hình/giây)
  python make_episode.py all    <thư mục tập>

story.json:
{ "title": "...", "voice": "Hải Đăng", "tts": "vieneu", "pause": 0.35,   # tts: vieneu (GPU, mặc định) | edge (dự phòng, cần mạng)
  "scenes": [ { <các trường scene của engine, KHÔNG cần duration>,
                "lines": ["câu đọc 1", "câu đọc 2"],      # lời dẫn của cảnh (bỏ trống = cảnh chỉ có hình)
                "hold": 1.0,                               # giây giữ hình khi không có lời (hoặc cộng thêm sau lời)
                "speaker": 0 } ] }                         # chỉ số actor nhép miệng theo giọng (bỏ = không ai nhép)
Miệng nhép theo ÂM LƯỢNG giọng (mở/đóng), không phải lip-sync theo âm vị.
"""
import hashlib, json, os, pathlib, re, subprocess, sys, wave
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ENGINE = HERE.parent / "engine"
# Python của VieNeu-TTS: đặt biến môi trường VIENEU_PY = <thư mục VieNeu-TTS>\.venv\Scripts\python.exe
VIENEU_PY = os.environ.get("VIENEU_PY", r"D:\Projects\VieNeu-TTS\.venv\Scripts\python.exe")
EDGE_VOICES = {"nam": "vi-VN-NamMinhNeural", "nu": "vi-VN-HoaiMyNeural"}
SR = 48000


def load(ep):
    return json.loads((ep / "story.json").read_text(encoding="utf-8"))


def key(text, voice):
    return hashlib.sha1(f"{voice}|{text}".encode("utf-8")).hexdigest()[:12]


def all_lines(story):
    for si, sc in enumerate(story["scenes"]):
        for li, text in enumerate(sc.get("lines", [])):
            yield si, li, text


def cmd_tts(ep):
    story = load(ep); voice = story.get("voice", "Hải Đăng")
    d = ep / "tts"; d.mkdir(exist_ok=True)
    jobs = []
    for _, _, text in all_lines(story):
        k = key(text, voice)
        if not (d / f"{k}.wav").exists() and not any(j["k"] == k for j in jobs):
            jobs.append({"text": text, "out": str(d / f"{k}.raw.wav"), "k": k})
    print(f"TTS: {len(jobs)} câu mới (giọng {voice})")
    if jobs:
        engine = story.get("tts") or ("vieneu" if pathlib.Path(VIENEU_PY).exists() else "edge")
        jf = d / "_jobs.json"; jf.write_text(json.dumps(jobs, ensure_ascii=False), encoding="utf-8")
        if engine == "vieneu":
            if not pathlib.Path(VIENEU_PY).exists():
                sys.exit(f"!! Không thấy VieNeu-TTS ở {VIENEU_PY} — đặt biến VIENEU_PY hoặc ghi \"tts\": \"edge\" trong story.json")
            subprocess.run([VIENEU_PY, str(HERE / "vieneu_batch.py"), "--jobs", str(jf), "--voice", voice], check=True)
        else:  # edge-tts (Microsoft, cần mạng): pip install edge-tts
            ev = voice if voice.startswith("vi-VN") else EDGE_VOICES["nu" if voice.lower() in ("nu", "nữ") else "nam"]
            print(f"  (dùng edge-tts, giọng {ev})")
            for j in jobs:
                subprocess.run([sys.executable, "-m", "edge_tts", "--voice", ev, "--text", j["text"],
                                "--write-media", j["out"]], check=True)
        for j in jobs:  # chuẩn hoá: mono 48k s16, cắt lặng đầu/cuối
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", j["out"], "-af",
                            "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                            "silenceremove=start_periods=1:start_threshold=-45dB,areverse",
                            "-ac", "1", "-ar", str(SR), "-sample_fmt", "s16", str(d / f"{j['k']}.wav")], check=True)
            os.remove(j["out"])
        jf.unlink()


def read_wav(p):
    with wave.open(str(p)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768


def chunks(text, maxw=16):
    """Chia câu thành mẩu sub ≤ maxw từ, ưu tiên cắt ở dấu câu."""
    parts = [p.strip() for p in re.split(r"(?<=[,;:.!?…])\s+", text) if p.strip()]
    out = []
    for p in parts:
        w = p.split()
        while len(w) > maxw:
            n = -(-len(w) // -(-len(w) // maxw))
            out.append(" ".join(w[:n])); w = w[n:]
        if w:
            if out and len(out[-1].split()) + len(w) <= 7:
                out[-1] += " " + " ".join(w)
            else:
                out.append(" ".join(w))
    i = 0  # mẩu ≤ 3 từ ghép vào mẩu sau (nếu tổng ≤ maxw + 2)
    while i < len(out) - 1:
        if len(out[i].split()) <= 3 and len(out[i].split()) + len(out[i + 1].split()) <= maxw + 2:
            out[i:i + 2] = [out[i] + " " + out[i + 1]]
        else:
            i += 1
    return out


def visemes(sig, t0, fps=15):
    """Miệng theo âm lượng: to → A/O/E luân phiên, nhỏ → M, lặng → rest."""
    hop = SR // fps; res = []
    shapes = ["A", "E", "O", "A", "E"]
    for i in range(0, len(sig), hop):
        r = float(np.sqrt(np.mean(sig[i:i + hop] ** 2) + 1e-12))
        sh = "rest" if r < 0.015 else ("M" if r < 0.04 else shapes[(i // hop) % len(shapes)])
        s, e = t0 + i / SR, t0 + min(len(sig), i + hop) / SR
        if res and res[-1]["shape"] == sh:
            res[-1]["end"] = round(e, 3)
        else:
            res.append({"start": round(s, 3), "end": round(e, 3), "shape": sh})
    return [v for v in res if v["shape"] != "rest"]


def cmd_build(ep):
    story = load(ep); voice = story.get("voice", "Hải Đăng"); pause = story.get("pause", 0.35)
    track, subs, scenes, T = [], [], [], 0.0
    for si, sc in enumerate(story["scenes"]):
        scene = {k: v for k, v in sc.items() if k not in ("lines", "hold", "speaker")}
        actors = [dict(a) for a in scene.get("actors", [])]
        local, vis = 0.0, []
        for li, text in enumerate(sc.get("lines", [])):
            p = ep / "tts" / f"{key(text, voice)}.wav"
            if not p.exists():
                sys.exit(f"!! thiếu giọng cho câu: {text[:50]}… — chạy tts trước")
            sig = read_wav(p); dur = len(sig) / SR
            lead = 0.15 if li == 0 else pause
            local += lead
            track.append((T + local, sig))
            vis += visemes(sig, local)
            cs = chunks(text); tot = sum(len(c) for c in cs); acc = 0
            for c in cs:
                s = T + local + dur * acc / tot; acc += len(c)
                subs.append({"start": round(s, 3), "end": round(T + local + dur * acc / tot, 3), "text": c})
            local += dur
        local += sc.get("hold", 0.0) + (0.25 if sc.get("lines") else 0)
        scene["duration"] = round(max(local, 0.5), 3)
        spk = sc.get("speaker")
        if spk is not None and spk < len(actors):
            actors[spk]["visemes"] = vis
            actors[spk].pop("motion", None) if actors[spk].get("motion") == "talk" else None
        if actors:
            scene["actors"] = actors
        scenes.append(scene); T += scene["duration"]
    out = np.zeros(int(T * SR) + SR, dtype=np.float32)
    for t0, sig in track:
        i = int(t0 * SR); out[i:i + len(sig)] += sig
    out = out[:int(T * SR)]
    raw = ep / "_narration_raw.wav"
    with wave.open(str(raw), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-ar", str(SR), str(ep / "narration.wav")], check=True)
    raw.unlink()
    for s in subs:  # sub liền mạch: kéo mẩu trước tới mẩu sau nếu hở < 0.4s
        pass
    for a, b in zip(subs, subs[1:]):
        if 0 < b["start"] - a["end"] < 0.4:
            a["end"] = b["start"]
    project = {"title": story.get("title", ""), "scenes": scenes}
    (ep / "project.json").write_text(json.dumps(project, ensure_ascii=False, indent=1), encoding="utf-8")
    (ep / "subs.json").write_text(json.dumps(subs, ensure_ascii=False, indent=1), encoding="utf-8")
    ts = lambda x: f"{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{int(x % 60):02d},{int(x * 1000 % 1000):03d}"
    (ep / "subs.srt").write_text("".join(f"{i + 1}\n{ts(s['start'])} --> {ts(s['end'])}\n{s['text']}\n\n"
                                         for i, s in enumerate(subs)), encoding="utf-8")
    print(f"BUILD: {len(scenes)} cảnh, {len(subs)} mẩu sub, tổng {T:.2f}s")


def cmd_render(ep, preview=False):
    subprocess.run(["node", "build.js"], cwd=ENGINE, check=True)
    name = "preview.mp4" if preview else "final.mp4"
    args = ["--width", "960", "--fps", "24"] if preview else ["--width", "1920", "--fps", "30"]
    subprocess.run([sys.executable, str(ENGINE / "export_skia.py"), str(ep / "project.json"), str(ep / name),
                    "--audio", str(ep / "narration.wav"), "--subs", str(ep / "subs.json")] + args, check=True)


if __name__ == "__main__":
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8")
    cmd, ep = sys.argv[1], pathlib.Path(sys.argv[2]).resolve()
    if cmd in ("tts", "all"):
        cmd_tts(ep)
    if cmd in ("build", "all"):
        cmd_build(ep)
    if cmd in ("render", "all"):
        cmd_render(ep, "--preview" in sys.argv)
