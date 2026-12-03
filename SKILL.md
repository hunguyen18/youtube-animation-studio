---
name: youtube-animation-studio
description: Dựng video YouTube hoạt hình 2D phẳng viền đậm (nhân vật dẫn chuyện tóc đen, kính tròn, hoodie cam, balo xám + dàn nhân vật phụ) từ một KỊCH BẢN — tự chia cảnh, chọn nền/nhân vật/tư thế/biểu cảm/camera, đọc giọng tiếng Việt (VieNeu-TTS chạy máy, edge-tts dự phòng), miệng nhép theo giọng, sub in cứng, xuất MP4 1080p bằng skia. Dùng khi người dùng gửi kịch bản và muốn "làm video hoạt hình", "dựng video animation", "video kể chuyện hoạt hình", "làm tập mới", hoặc gọi /youtube-animation-studio; cũng dùng khi cần thêm nhân vật, nền, đạo cụ, chuyển động cho engine.
---
# YouTube Animation Studio (V1.3)

Giao tiếp bằng tiếng Việt trừ khi được yêu cầu khác. Giữ nguyên ngôn ngữ và TOÀN BỘ nội dung kịch bản.

Trước khi làm, đọc:
- `references/workflow.md`: cài đặt lần đầu, quy trình mỗi tập, kiểm tra chất lượng.
- `references/story-format.md`: định dạng `story.json` và danh sách tư thế, biểu cảm, nhân vật, nền, đạo cụ.
- `engine/CLAUDE.md`: API engine và cách mở rộng nhân vật, nền, đạo cụ, con vật, chuyển động.
- `examples/*.story.json`: 3 tập mẫu đã chạy tốt. Nên xem trước khi viết story.json mới.

Lần đầu trên máy mới, hoặc khi người dùng nhờ "cài skill": làm theo `INSTALL-FOR-CLAUDE.md`.

## Đầu vào
Chỉ BẮT BUỘC có kịch bản (dán chữ hoặc file). Thời lượng, giọng đọc và độ phân giải là tùy chọn, KHÔNG hỏi nếu người dùng không nêu. Mặc định: giọng "Hải Đăng" (VieNeu), 1920×1080, 30 fps. Thời lượng cuối là KẾT QUẢ đo từ giọng đọc thật, không phải đầu vào.

## Làm
1. **Dự án**: tìm (hoặc tạo, chỉ lần đầu) thư mục dự án ghi được bên ngoài skill, ví dụ `<ổ>/Hoat-hinh/`. Copy `engine/`, `tools/`, `channel-assets/` của skill vào đó NẾU CHƯA CÓ. Không bao giờ ghi đè engine đã nâng cấp trong dự án. Chạy kiểm tra môi trường, `node build.js`, `node test.cjs` (xem workflow).
2. **Chia cảnh**: tạo `episodes/<slug>/script.txt` (kịch bản gốc) và `story.json`. Mỗi cảnh có 1–3 câu lời đọc (`lines`), nền, nhân vật, tư thế, biểu cảm, camera, chuyển cảnh, chữ. Đa dạng cỡ cảnh và chuyển động, tránh các slide tĩnh lặp lại. Không bịa thông tin; đánh dấu những chi tiết không kiểm chứng được để báo người dùng.
3. **Thiếu tài sản thì vẽ thêm** (nền, nhân vật phụ, đạo cụ) vào `characters.js` / `backgrounds.js` / `engine.js` của DỰ ÁN, theo phong cách hiện có: viền mực đậm, màu phẳng. Giữ nguyên nhận diện nhân vật chính `hero`. Sau đó `node build.js && node test.cjs`, rồi render vài khung kiểm tra và tự xem.
4. **Giọng + timeline**: `python tools/make_episode.py tts <tập>` rồi `build <tập>`. Thời lượng cảnh tự khớp giọng thật; có sub json/srt; âm thanh chuẩn −14 LUFS.
5. **Bản xem nhanh**: `render <tập> --preview` (960px, 24fps). Trích khung đầu, giữa, cuối và ranh giới cảnh để tự kiểm tra: chữ, sub, nhân vật tràn khung, che mặt, thứ tự lớp. Gửi người dùng duyệt. Lần đầu dùng hoặc khi đổi phong cách hình ảnh: phải có duyệt hình trước khi render dài.
6. **Bản cuối**: `render <tập>` (1080p30). Kiểm tra bằng `ffprobe` (H.264, 1920×1080, có audio, thời lượng). Giao MP4 + SRT. Báo trung thực: miệng nhép theo ÂM LƯỢNG, không phải lip-sync theo âm vị.
7. **Lưu**: ghi `project-state.md` (phiên bản engine, tài sản mới, bản đã duyệt) và cập nhật changelog khi sửa engine.

Nếu không chạy được lệnh (thiếu công cụ hay quyền): giao `story.json` và lệnh chạy cụ thể; KHÔNG được nói là đã render khi chưa render. Chỉ cài phần mềm khi người dùng cho phép. Không tự đăng video lên đâu cả. Không sao chép nhân vật hay nhận diện đặc trưng của kênh khác.
