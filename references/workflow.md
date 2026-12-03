# Quy trình sản xuất

## 1. Cài đặt lần đầu (1 lần mỗi máy)
Kiểm tra (dùng kết quả lệnh thật, không đoán):
```
node --version          # Node.js 18+
python --version        # Python 3.10+
ffmpeg -version         # FFmpeg có trong PATH
python -c "import skia, numpy; print('ok')"
```
Thiếu gói Python thì HỎI người dùng trước, rồi chạy: `python -m pip install -r engine/requirements.txt`.

Giọng đọc, chọn 1 trong 2:
- **VieNeu-TTS** (khuyên dùng, chạy máy, cần GPU NVIDIA): cài theo https://github.com/pnnbao97/VieNeu-TTS. Python của nó mặc định ở `D:\Projects\VieNeu-TTS\.venv\Scripts\python.exe`; nếu cài chỗ khác thì đặt biến môi trường `VIENEU_PY` trỏ tới python.exe đó. Xem danh sách giọng: `"<VIENEU_PY>" tools/vieneu_batch.py --list`.
- **edge-tts** (dự phòng, cần mạng, không cần GPU): `python -m pip install edge-tts`, rồi ghi `"tts": "edge"` trong story.json. Giọng: `"voice": "nam"` (NamMinh) / `"nu"` (HoaiMy) hoặc tên đầy đủ `vi-VN-...Neural`.
Không có cả hai: dừng lại, báo người dùng. Không giả lập giọng đọc.

Tạo thư mục dự án (ví dụ `E:\Hoat-hinh`, hỏi người dùng nếu chưa rõ chỗ):
```
<dự án>/engine/  tools/  channel-assets/  episodes/  project-state.md
```
Copy `engine/`, `tools/`, `channel-assets/` từ skill vào đó nếu chưa có. Sau đó:
```
cd <dự án>/engine && node build.js && node test.cjs
```
Thử nhanh: copy `examples/pilot-dich-nhay-mua.story.json` thành `<dự án>/episodes/pilot/story.json`, rồi
```
python <dự án>/tools/make_episode.py all <dự án>/episodes/pilot
```
→ khoảng 30 giây video `final.mp4`. Xem khung hình, cho người dùng duyệt phong cách, rồi ghi kết quả duyệt vào `project-state.md`.

## 2. Mỗi tập
1. `episodes/<slug>/script.txt` = kịch bản gốc, giữ nguyên.
2. Viết `story.json` (xem `story-format.md`):
   - Chia kịch bản theo thứ tự thành cảnh, mỗi cảnh 1–3 câu. Mỗi câu trong `lines` nên ngắn hơn khoảng 35 từ; câu dài thì tách ở dấu phẩy hoặc dấu chấm. TOÀN BỘ chữ trong kịch bản phải nằm trong `lines`, đúng thứ tự, không thêm bớt.
   - Mở và kết bằng `hero` ở nền `studio` (nhân vật dẫn chuyện, `speaker: 0`). Phần kể dùng nền và nhân vật phù hợp chủ đề.
   - Thay đổi liên tục: camera zoom/pan, chuyển cảnh fade/slide, tư thế và biểu cảm theo nội dung, `motion` (talk/bob/walk/wave/dance).
   - Có địa danh hoặc năm thì thêm chữ `{"text":..., "box":"#1b1a1d", "color":"#ffffff", "fixed":true}`.
3. Thiếu nền/nhân vật/đạo cụ: thêm vào module engine của dự án (xem `engine/CLAUDE.md` mục V3.1). Sau đó `node build.js && node test.cjs`, render thử một khung và tự xem.
4. Chạy lần lượt:
```
python tools/make_episode.py tts    episodes/<slug>
python tools/make_episode.py build  episodes/<slug>
python tools/make_episode.py render episodes/<slug> --preview
```
5. Tự kiểm tra bản xem nhanh: trích khung hình bằng ffmpeg (`-vf "select=...,tile=2x3"`) rồi xem ảnh. Lỗi hay gặp: chữ bị camera đẩy ra ngoài (dùng `fixed`), nhân vật tràn khung khi zoom, sub che mặt, nhân vật chồng lên nhau. Sửa xong mới gửi người dùng.
6. Người dùng duyệt thì chạy `render episodes/<slug>` (1080p30), rồi kiểm tra:
```
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration -of compact final.mp4
```
7. Giao: `final.mp4`, `subs.srt`, `story.json`. Báo thời lượng đo được.

Đổi giọng: sửa `"voice"`, rồi chạy lại `tts` + `build` + `render`. Giọng được cache theo (giọng, câu), nên chỉ câu mới mới phải đọc lại.

## 3. Hiệu năng
`export_skia.py` render song song (mặc định số nhân CPU − 2), khoảng 30–100 khung/giây trên máy 8+ nhân. Video 10 phút ở 30 fps là 18.000 khung, mất khoảng 3–10 phút. Kiểm tra dung lượng đĩa trước khi làm video dài.

## 4. Chia sẻ lại skill
Copy `engine/`, `tools/`, `channel-assets/` mới nhất của dự án vào skill, cập nhật `CHANGELOG.md` và tài liệu, rồi nén thư mục `youtube-animation-studio/`. KHÔNG kèm `episodes/` (kịch bản và giọng riêng), file `.bak` hay cache.
