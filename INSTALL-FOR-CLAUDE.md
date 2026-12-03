# Hướng dẫn cài đặt dành cho Claude

File này dành cho **Claude (Claude Code)** khi người dùng nhờ cài skill `youtube-animation-studio`. Làm lần lượt từng bước. Giao tiếp với người dùng bằng tiếng Việt, ngắn gọn, nói rõ bước nào xong và bước nào lỗi.

Nguyên tắc:
- Chỉ dùng **kết quả lệnh thật**. Không đoán, không báo "đã cài" khi chưa chạy lệnh kiểm tra.
- **Hỏi người dùng trước** khi cài phần mềm hoặc gói Python (pip, winget, brew).
- Không ghi đè thư mục dự án đã có, vì engine trong dự án có thể đã được nâng cấp.

## 1. Đưa skill vào thư mục skills
Thư mục đích:
- Windows: `%USERPROFILE%\.claude\skills\youtube-animation-studio`
- macOS/Linux: `~/.claude/skills/youtube-animation-studio`

Nếu thư mục đã tồn tại và là repo git: `git -C <đích> pull`. Nếu chưa có: `git clone https://github.com/hunguyen18/youtube-animation-studio <đích>`.
Kiểm tra có file `<đích>/SKILL.md`.

## 2. Kiểm tra phần mềm
```
git --version
node --version            # cần 18 trở lên
python --version          # cần 3.10 trở lên (Windows có thể là `py`)
ffmpeg -version
python -c "import skia, numpy; print('ok')"
```
Thiếu thứ gì thì báo người dùng và đề xuất đúng lệnh cài (xem README, Bước 1). Chỉ chạy lệnh cài khi họ đồng ý. Thiếu `skia`/`numpy`: `python -m pip install skia-python numpy`.

## 3. Giọng đọc
- Kiểm tra VieNeu-TTS: nếu biến môi trường `VIENEU_PY` có giá trị thì dùng nó, không thì xem `D:\Projects\VieNeu-TTS\.venv\Scripts\python.exe` có tồn tại không.
  Có VieNeu thì liệt kê giọng: `"<VIENEU_PY>" <đích>/tools/vieneu_batch.py --list`.
- Không có VieNeu: kiểm tra `python -c "import edge_tts"`. Thiếu thì đề xuất `python -m pip install edge-tts` (hỏi trước). Với edge-tts, story.json ghi `"tts": "edge"` và `"voice": "nam"` hoặc `"nu"`.
- Không có cả hai: dừng lại, giải thích hai lựa chọn cho người dùng.

## 4. Tạo thư mục dự án
Hỏi người dùng muốn đặt ở đâu (gợi ý `E:\Hoat-hinh`, `D:\Hoat-hinh` hoặc `~/Hoat-hinh`). Thư mục dự án phải nằm NGOÀI thư mục skill.
Nếu dự án CHƯA có `engine/`: copy `engine/`, `tools/`, `channel-assets/` từ skill sang, rồi tạo `episodes/` và `project-state.md`.
```
cd <dự án>/engine
node build.js
node test.cjs      # phải in 2 dòng PASS
```

## 5. Chạy thử video mẫu
```
mkdir <dự án>/episodes/mau-emu
copy <đích>/examples/cuoc-chien-chim-emu.story.json → <dự án>/episodes/mau-emu/story.json
   (dùng edge-tts thì sửa "voice": "nam" và thêm "tts": "edge")
python <dự án>/tools/make_episode.py all <dự án>/episodes/mau-emu
```
Kết quả mong đợi: `final.mp4` dài khoảng 25–27 giây, 1920×1080. Kiểm tra bằng:
```
ffprobe -v error -show_entries stream=codec_name,width,height:format=duration -of compact <dự án>/episodes/mau-emu/final.mp4
```
Trích 2–3 khung hình (ffmpeg `-ss` + `-frames:v 1`), xem ảnh để chắc hình và sub hiển thị đúng, rồi gửi video cho người dùng.

## 6. Ghi lại và báo cáo
Ghi vào `<dự án>/project-state.md`: phiên bản skill (đọc trong CHANGELOG.md), engine V3.3, giọng đọc đang dùng, đường dẫn dự án.
Báo người dùng: đã cài gì, video mẫu nằm ở đâu, và cách dùng: *"gõ `/youtube-animation-studio` rồi dán kịch bản"*.

Từ đây trở đi, mỗi tập mới làm theo `SKILL.md` và `references/workflow.md`.
