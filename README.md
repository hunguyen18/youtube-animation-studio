# 🎬 YouTube Animation Studio: skill Claude Code làm video hoạt hình từ kịch bản

Bạn đưa **một kịch bản tiếng Việt**, Claude tự làm hết phần còn lại:

- chia kịch bản thành cảnh, chọn nền, nhân vật, tư thế, biểu cảm, camera
- đọc giọng tiếng Việt (VieNeu-TTS chạy trên máy, hoặc edge-tts miễn phí)
- cho nhân vật nhép miệng, chèn sub, xuất **MP4 Full HD 1080p**

Hình được vẽ hoàn toàn bằng code (2D phẳng, viền đậm). Không cần API trả phí, không cần biết vẽ, không cần biết dựng phim.

| | | |
|---|---|---|
| ![Dịch nhảy múa 1518](docs/demo-1.jpg) | ![Cuộc chiến vì cái xô gỗ](docs/demo-2.jpg) | ![Cuộc chiến chim emu](docs/demo-3.jpg) |
| *Dịch nhảy múa năm 1518* | *Cuộc chiến vì một cái xô gỗ* | *Cuộc chiến với chim emu* |

---

## 📋 Bạn cần gì?

| Thứ cần có | Ghi chú |
|---|---|
| Máy tính Windows, macOS hoặc Linux | CPU càng nhiều nhân, xuất video càng nhanh |
| Tài khoản Claude có dùng được **Claude Code** | Gói Pro / Max / Team, hoặc API |
| Khoảng 2 GB ổ đĩa trống | Cho phần mềm và video xuất ra |
| *(Không bắt buộc)* Card đồ họa NVIDIA | Để dùng giọng VieNeu-TTS (hay nhất, chạy offline). Không có thì dùng edge-tts |

---

## 🚀 Cài đặt từ A đến Z

> **Cách nhanh nhất:** làm xong **Bước 1** và **Bước 2**, rồi ở **Bước 3** dán đoạn lệnh có sẵn cho Claude. Claude sẽ tự cài và kiểm tra phần còn lại.

### Bước 1: Cài phần mềm nền (1 lần)

Cần 4 thứ: **Git, Node.js, Python, FFmpeg**.

**Windows:** mở **PowerShell** rồi dán từng dòng:
```powershell
winget install --id Git.Git -e
winget install --id OpenJS.NodeJS.LTS -e
winget install --id Python.Python.3.12 -e
winget install --id Gyan.FFmpeg -e
```
Cài xong, **đóng PowerShell rồi mở lại** để máy nhận lệnh mới.

**macOS** (cần [Homebrew](https://brew.sh)):
```bash
brew install git node python ffmpeg
```

Kiểm tra (mỗi lệnh phải in ra số phiên bản):
```powershell
git --version
node --version
python --version
ffmpeg -version
```

Cài 2 thư viện Python:
```powershell
python -m pip install skia-python numpy
```

### Bước 2: Cài Claude Code

Bạn chọn một trong hai:
- **Ứng dụng Claude Desktop** (Windows/macOS): tải ở https://claude.ai/download, mở tab **Code**.
- **Claude Code trong terminal:** làm theo hướng dẫn chính thức ở https://docs.anthropic.com/en/docs/claude-code

### Bước 3: Cài skill

**Cách A (dễ nhất): nhờ Claude cài.** Mở Claude Code rồi dán nguyên đoạn này:

```text
Hãy cài skill youtube-animation-studio từ https://github.com/hunguyen18/youtube-animation-studio cho tôi.
Làm đúng theo file INSTALL-FOR-CLAUDE.md trong repo đó: clone vào thư mục skills của Claude,
kiểm tra phần mềm, cài thư viện còn thiếu (hỏi tôi trước), tạo thư mục dự án và chạy thử video mẫu.
```

**Cách B: tự cài bằng lệnh.**

Windows (PowerShell):
```powershell
git clone https://github.com/hunguyen18/youtube-animation-studio "$env:USERPROFILE\.claude\skills\youtube-animation-studio"
```
macOS / Linux:
```bash
git clone https://github.com/hunguyen18/youtube-animation-studio ~/.claude/skills/youtube-animation-studio
```
Xong thì **khởi động lại Claude Code** để nó nhận skill mới.

### Bước 4: Chọn giọng đọc

| Giọng | Ưu điểm | Cài thế nào |
|---|---|---|
| **VieNeu-TTS** (khuyên dùng) | Giọng tự nhiên, 25 giọng, chạy offline | Cần card NVIDIA. Cài theo https://github.com/pnnbao97/VieNeu-TTS. Nếu không cài ở `D:\Projects\VieNeu-TTS`, đặt biến môi trường `VIENEU_PY` = đường dẫn tới `.venv\Scripts\python.exe` của VieNeu |
| **edge-tts** (dự phòng) | Không cần GPU, cài 1 dòng | `python -m pip install edge-tts`, cần có internet khi đọc |

Giọng mặc định là **Hải Đăng** (VieNeu, nam, giọng Bắc). Một số giọng khác: Thiện Minh, Adam bựa, Trúc Ly, Ngọc Huyền, Thái Sơn…
Dùng edge-tts thì chỉ cần nói với Claude: *"dùng edge-tts, giọng nam"*.

### Bước 5: Chạy thử video mẫu

Trong Claude Code, gõ:
```text
/youtube-animation-studio chạy thử video mẫu cuộc chiến chim emu
```
Claude sẽ tạo thư mục dự án (ví dụ `E:\Hoat-hinh`), đọc giọng rồi xuất khoảng 26 giây video. Chạy được video này nghĩa là đã cài đủ.

---

## ✍️ Làm video từ kịch bản của bạn

1. Viết kịch bản: chỉ cần lời đọc, không cần ghi cảnh. **Khoảng 110 chữ ra khoảng 25–30 giây.**
2. Trong Claude Code gõ `/youtube-animation-studio` rồi dán kịch bản (hoặc đính kèm file `.txt` / `.docx`).
3. Claude chia cảnh, vẽ thêm những nền, nhân vật, con vật còn thiếu, đọc giọng, rồi gửi **bản xem nhanh** (960px).
4. Bạn góp ý, ví dụ: *"cảnh 3 cho nhân vật buồn hơn"*, *"đổi giọng Thiện Minh"*.
5. Claude xuất **bản cuối 1080p** kèm file sub `.srt`.

Kết quả nằm ở `<thư mục dự án>/episodes/<tên tập>/final.mp4`.

**Mẹo:**
- Chủ đề mới (Ai Cập, cung điện, khủng long…) thì Claude phải vẽ thêm, nên **tập đầu tiên của mỗi chủ đề lâu hơn**. Các tập sau dùng lại được.
- Ghi rõ địa danh, năm tháng trong kịch bản, Claude sẽ tự thêm nhãn như *"Tây Úc, năm 1932"*.
- Kịch bản được **giữ nguyên chữ**, Claude không tự cắt bớt hay thêm lời.

---

## 🔄 Cập nhật skill lên bản mới

```powershell
cd "$env:USERPROFILE\.claude\skills\youtube-animation-studio"
git pull
```
Thư mục **dự án** của bạn (nơi chứa các tập đã làm và nền, nhân vật Claude vẽ thêm) không bị ghi đè.

---

## ❓ Lỗi thường gặp

| Lỗi | Cách xử lý |
|---|---|
| `node` / `python` / `ffmpeg` *is not recognized* | Chưa cài, hoặc chưa mở lại terminal sau khi cài (Bước 1) |
| `No module named skia` | `python -m pip install skia-python numpy` |
| `Không thấy VieNeu-TTS ở ...` | Đặt biến `VIENEU_PY`, hoặc bảo Claude *"dùng edge-tts"* |
| Gõ `/youtube-animation-studio` không thấy gì | Kiểm tra có file `~/.claude/skills/youtube-animation-studio/SKILL.md` không, rồi khởi động lại Claude Code |
| Xuất video chậm | Bình thường khoảng 20–100 khung hình/giây tùy máy. Video 10 phút mất khoảng 5–15 phút |

---

## ⚠️ Giới hạn hiện tại

- Miệng nhân vật nhép theo **âm lượng** giọng, không khớp chính xác từng âm.
- Tay chân mới có 1 khớp (vai, hông): chưa có khuỷu tay, đầu gối, chưa ngồi hay cúi được.
- Nhân vật phụ dùng chung khuôn mặt với nhân vật chính, khác nhau ở tóc, mũ, râu, trang phục.

## 📁 Cấu trúc repo

```
SKILL.md                 ← Claude đọc file này đầu tiên
INSTALL-FOR-CLAUDE.md    ← hướng dẫn cài đặt dành cho Claude
references/              ← quy trình làm tập + định dạng story.json
engine/                  ← engine vẽ (JavaScript) + bộ xuất video (Python/skia)
tools/make_episode.py    ← giọng đọc → timeline → sub → MP4
examples/                ← 3 kịch bản mẫu đã chạy tốt
channel-assets/          ← font Montserrat (SIL OFL)
```

## 📜 Bản quyền

- Font Montserrat: SIL Open Font License (`channel-assets/OFL-Montserrat.txt`).
- VieNeu-TTS và edge-tts là dự án riêng, theo giấy phép của từng dự án.

## 👤 Tác giả

**hunguyen18** · https://github.com/hunguyen18

Có lỗi hoặc góp ý? Mở [Issue](https://github.com/hunguyen18/youtube-animation-studio/issues) trên repo này.
