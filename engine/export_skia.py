"""Xuất MP4 bằng skia (không cần cairosvg/Cairo). Chạy song song nhiều luồng, in sub cứng.

python export_skia.py <project.json> <out.mp4> [--fps 30] [--width 1920] [--audio narration.wav]
                      [--subs subs.json] [--workers 6] [--start-sec 0 --dur-sec 0]

subs.json: [{"start": 0.0, "end": 2.1, "text": "..."}]  (giây, theo timeline video)
"""
import argparse, html, json, os, pathlib, re, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ProcessPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent
FONT = ROOT.parent / "channel-assets" / "Montserrat-Bold.ttf"
FONT_T = ROOT.parent / "channel-assets" / "Montserrat-Black.ttf"
TEXT_RE = re.compile(r'<text x="([-\d.]+)" y="([-\d.]+)" font-size="([\d.]+)" fill="([^"]*)" text-anchor="middle"[^>]*?(?: data-box="([^"]*)")?( data-fixed="1")?>(.*?)</text>', re.S)
CAM_RE = re.compile(r'<g transform="translate\(640 360\) scale\(([-\d.e]+)\) translate\(([-\d.e]+) ([-\d.e]+)\)">')
NAMED = {"white": "#ffffff", "black": "#000000"}


def color(skia, c, alpha=1.0):
    c = NAMED.get(c.lower(), c).lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    return skia.Color(int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16), int(255 * alpha))


def split_texts(svg):
    """Tách <text> khỏi SVG (skia SVGDOM không có font) → vẽ lại bằng Montserrat, theo camera."""
    cam = CAM_RE.search(svg)
    z, tx, ty = (float(cam.group(1)), float(cam.group(2)), float(cam.group(3))) if cam else (1, -640, -360)
    fade = svg.find('<g opacity="')
    fade_a = float(svg[fade + 12:svg.index('"', fade + 12)]) if fade >= 0 else 1
    items = []
    for m in TEXT_RE.finditer(svg):
        a = fade_a if fade >= 0 and m.start() > fade else 1.0
        x, y, size = float(m.group(1)), float(m.group(2)), float(m.group(3))
        if m.group(6):  # chữ cố định trên màn hình, không theo camera
            items.append((x, y, size, m.group(4), m.group(5), html.unescape(m.group(7)), a))
        else:
            items.append((640 + z * (x + tx), 360 + z * (y + ty), size * z, m.group(4), m.group(5), html.unescape(m.group(7)), a))
    return TEXT_RE.sub("", svg), items


def draw_texts(skia, cv, items, W):
    k = W / 1280
    tf = skia.Typeface.MakeFromFile(str(FONT_T))
    for x, y, size, fill, box, text, a in items:
        if a <= 0.01:
            continue
        font = skia.Font(tf, size * k)
        w = font.measureText(text)
        X, Y = x * k - w / 2, y * k
        if box:
            px, py = size * k * 0.45, size * k * 0.28
            cv.drawRRect(skia.RRect(skia.Rect(X - px, Y - size * k * 0.82 - py, X + w + px, Y + size * k * 0.2 + py), size * k * 0.25, size * k * 0.25),
                         skia.Paint(AntiAlias=True, Color=color(skia, box, a)))
        cv.drawString(text, X, Y, font, skia.Paint(AntiAlias=True, Color=color(skia, fill, a)))


def wrap(text, font, maxw):
    """1 dòng nếu vừa; nếu không thì chia 2 dòng cân nhau (không để trơ 1 chữ)."""
    words = text.split()
    if font.measureText(text) <= maxw or len(words) < 2:
        return [text]
    best = min(range(1, len(words)), key=lambda i: max(font.measureText(" ".join(words[:i])), font.measureText(" ".join(words[i:]))))
    return [" ".join(words[:best]), " ".join(words[best:])]


def wrap_greedy(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.measureText(t) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_sub(skia, cv, text, W, H):
    size = round(H * 0.040)
    font = skia.Font(skia.Typeface.MakeFromFile(str(FONT)), size)
    lines = wrap(text, font, W * 0.70)[:2]
    lh, px, py = size * 1.30, size * 0.6, size * 0.35
    y0 = H * 0.955 - lh * len(lines) - py * 2
    for k, ln in enumerate(lines):
        w = font.measureText(ln)
        top = y0 + lh * k + (0 if k == 0 else py)
        bot = y0 + lh * (k + 1) + py * (2 if k == len(lines) - 1 else 1)
        cv.drawRRect(skia.RRect(skia.Rect(W / 2 - w / 2 - px, top, W / 2 + w / 2 + px, bot), size * 0.2, size * 0.2),
                     skia.Paint(AntiAlias=True, Color=skia.Color(20, 20, 24, 205)))
        cv.drawString(ln, W / 2 - w / 2, y0 + py + lh * k + size * 0.98, font, skia.Paint(AntiAlias=True, Color=skia.ColorWHITE))


def render_chunk(args):
    project, fps, W, start, count, subs, seg = args
    import skia
    H = W * 9 // 16
    node = subprocess.Popen(["node", str(ROOT / "stream.cjs"), project, str(fps), str(start), str(count)],
                            stdout=subprocess.PIPE, bufsize=1 << 20)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra" if skia.kN32_ColorType == skia.kBGRA_8888_ColorType else "rgba",
                           "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "18", "-pix_fmt", "yuv420p", seg], stdin=subprocess.PIPE)
    surf = skia.Surface(W, H)
    cv = surf.getCanvas()
    n = 0
    for line in node.stdout:
        svg, texts = split_texts(json.loads(line))
        data = svg.encode("utf-8")
        dom = skia.SVGDOM.MakeFromStream(skia.MemoryStream(data, True))
        if dom is None:
            raise RuntimeError(f"SVG lỗi ở khung {start + n}")
        dom.setContainerSize(skia.Size(1280, 720))
        cv.save(); cv.clear(skia.ColorWHITE); cv.scale(W / 1280, H / 720); dom.render(cv); cv.restore()
        draw_texts(skia, cv, texts, W)
        t = (start + n) / fps
        for s in subs:
            if s["start"] <= t < s["end"]:
                draw_sub(skia, cv, s["text"], W, H)
                break
        ff.stdin.write(surf.makeImageSnapshot().tobytes())
        n += 1
    node.wait(); ff.stdin.close(); ff.wait()
    if node.returncode or ff.returncode:
        raise RuntimeError(f"chunk {start} lỗi (node {node.returncode}, ffmpeg {ff.returncode})")
    return n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project"); ap.add_argument("output")
    ap.add_argument("--fps", type=int, default=30); ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--audio"); ap.add_argument("--subs")
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 4) - 2))
    ap.add_argument("--start-sec", type=float, default=0); ap.add_argument("--dur-sec", type=float, default=0)
    a = ap.parse_args()
    project = str(pathlib.Path(a.project).resolve())
    total = int(subprocess.run(["node", str(ROOT / "stream.cjs"), project, str(a.fps)], env={**os.environ, "COUNT_ONLY": "1"},
                               capture_output=True, text=True, check=True).stdout.strip())
    f0 = int(a.start_sec * a.fps)
    f1 = min(total, f0 + int(a.dur_sec * a.fps)) if a.dur_sec else total
    subs = json.loads(open(a.subs, encoding="utf-8").read()) if a.subs else []
    t0 = time.time()
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="anim_", dir=str(pathlib.Path(a.output).resolve().parent)))
    try:
        step = max(a.fps * 2, -(-(f1 - f0) // a.workers))
        jobs = [(project, a.fps, a.width, s, min(step, f1 - s), subs, str(tmp / f"seg{i:04d}.mp4"))
                for i, s in enumerate(range(f0, f1, step))]
        with ProcessPoolExecutor(a.workers) as ex:
            done = sum(ex.map(render_chunk, jobs))
        lst = tmp / "list.txt"
        lst.write_text("".join(f"file '{j[-1]}'\n" for j in jobs), encoding="utf-8")
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst)]
        if a.audio:
            cmd += ["-ss", str(f0 / a.fps), "-t", str((f1 - f0) / a.fps), "-i", a.audio,
                    "-map", "0:v:0", "-map", "1:a:0", "-af", "apad", "-shortest", "-c:a", "aac", "-b:a", "192k"]
        cmd += ["-c:v", "copy", "-movflags", "+faststart", a.output]
        subprocess.run(cmd, check=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    dt = time.time() - t0
    print(f"OK {done} khung ({done / a.fps:.1f}s video) trong {dt:.1f}s — {done / max(dt, 1e-6):.1f} khung/giây -> {a.output}")


if __name__ == "__main__":
    main()
