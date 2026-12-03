#!/usr/bin/env python3
"""vieneu_batch — đọc nhiều câu bằng VieNeu-TTS trong 1 lần nạp mô hình (GPU tự gom batch).

Chạy bằng Python CỦA VIENEU (không phải .venv của skill), do dub_vi.py gọi:
  <VieNeu-TTS>/.venv/Scripts/python.exe vieneu_batch.py --jobs jobs.json --voice "Trúc Ly"
  <VieNeu-TTS>/.venv/Scripts/python.exe vieneu_batch.py --list

jobs.json: [{"text": "...", "out": "D:/.../tts/001.src.wav"}, ...]  → mỗi câu 1 file wav 48 kHz.
"""
import argparse
import json
import sys


def main():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs")
    ap.add_argument("--voice", default="Trúc Ly")
    ap.add_argument("--list", action="store_true", help="in danh sách giọng có sẵn rồi thoát")
    a = ap.parse_args()

    from vieneu import Vieneu
    tts = Vieneu()
    if a.list:
        for label, vid in tts.list_preset_voices():
            print(f"{vid}\t{label}")
        return
    jobs = json.loads(open(a.jobs, encoding="utf-8").read())
    if not jobs:
        return
    names = {vid for _, vid in tts.list_preset_voices()}
    if a.voice not in names:
        sys.exit(f"!! giọng '{a.voice}' không có trong VieNeu — chạy --list để xem tên đúng")
    audios = tts.infer_batch([j["text"] for j in jobs], voice=a.voice)
    for j, au in zip(jobs, audios):
        tts.save(au, j["out"])
        print(f"  VieNeu đọc → {j['out']}", flush=True)


if __name__ == "__main__":
    main()
