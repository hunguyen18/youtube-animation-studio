# Quy tắc sản xuất video — Animation Engine V2
Bạn là người duy trì mã nguồn và dựng video cho kênh. Đọc characters.js, backgrounds.js, engine.js, example.json trước khi sửa. Không tạo lại hero bằng AI. Hero dùng tóc đen, kính tròn, hoodie cam, balo xám; giữ hình học hiện có trừ khi chủ kênh yêu cầu đổi. Các ảnh approved trong references chỉ là chuẩn đối chiếu, không phải tài sản vector chính xác.

## Quy trình mỗi tập
1. Nhận chủ đề, viết kịch bản và storyboard theo thời lượng giọng đọc. Không bịa thông tin. Chia thành scene, chọn actor, background, props và text. Tạo project JSON riêng cho mỗi tập, không ghi đè example.json.
2. Dùng schema dưới đây; tọa độ 1280×720, actor x là tâm thân, y là vị trí chân gần đúng, scale mặc định 1, thứ tự actor quyết định lớp trước sau. Props nằm sau actor. Chữ nằm trên tất cả.
3. Chạy node build.js trong thư mục dự án sau mỗi thay đổi nguồn. Mở index.html offline, tải JSON, xem từng cảnh và toàn bộ timeline. Kiểm tra tràn khung, chữ, nhận diện, tư thế, màu, thứ tự lớp.
4. Chạy node render.cjs episode.json frames 30 để xuất chuỗi SVG. Dùng thư mục frames mới cho mỗi lần render. Nếu có rsvg-convert và FFmpeg, chuyển mỗi SVG sang PNG 1920×1080 rồi ghép video (lệnh mẫu bên dưới). Nếu môi trường Claude không hỗ trợ terminal, trả file nguồn/JSON và hướng dẫn chủ kênh chạy trên máy; không tuyên bố đã render.
5. Đồng bộ thời lượng cảnh với voice-over thật. Motion talk chỉ luân phiên 2 biểu cảm, không phải lip-sync theo âm vị. Walk chỉ dịch chuyển với pose đi bộ tĩnh. Chưa có camera, tween tay chân, audio editor hay chuyển cảnh nâng cao; bổ sung nếu cần.

## API JSON
Root: title, scenes (array). Scene: duration (giây >0), background (ID), actors[], props[], texts[]. Actor: id, x,y,scale,pose (0–11),emotion (0–7),flip (boolean),motion (talk/bob/walk hoặc bỏ trống),speed (px/s cho walk), shirt/bag/skin/hair (mã #RRGGBB), glasses/backpack (boolean). Không truyền màu 3 ký tự cho actor. Prop: id,x,y,scale. Text: text,x,y,size,color. Xem example.json.
Pose: 0 đứng,1 giải thích,2 chỉ trái,3 chỉ phải,4 suy nghĩ,5 khoanh tay,6 chào,7 laptop,8 đọc sách,9 ngạc nhiên,10 ăn mừng,11 đi bộ. Emotion: 0 vui,1 bình thường,2 suy nghĩ,3 bất ngờ,4 buồn,5 giận,6 bối rối,7 hào hứng.
Cast: hero,friend,teacher,expert. Background: white,studio,classroom,office,city,park,tech. Prop: desk,laptop,book,board.

## Tự mở rộng code
- Nhân vật mới đơn giản: thêm ID vào cast trong characters.js, ví dụ `cast.colleague={hair:'#503529',shirt:'#567a91',glasses:false,backpack:false};`. Nhân vật phụ hiện là biến thể cùng hình học; để có dáng tóc, đầu, trang phục khác, thêm tham số hình học vào character() hoặc tách hàm renderer mới và dispatch theo ID trong engine.js. Không đổi hero mặc định. Giữ viền đậm, màu phẳng, tỷ lệ nhất quán; tạo ảnh kiểm tra để chủ kênh duyệt khi thay đổi nhận diện.
- Background: thêm `backgrounds.library=()=>rect(0,0,1280,720,'#ece4d9')+rect(100,100,400,500,'#a58b71');` vào backgrounds.js. Dùng SVG path/rect/ellipse, không URL ngoài. Prop mới: thêm props.<id> trả chuỗi SVG quanh gốc tọa độ 0,0.
- Animation mới: mở rộng frame() theo thời gian local t. Giữ render xác định theo time, không Math.random, không dùng DOM trong engine. Thêm kiểm thử scene biên và tổ hợp actor. Sửa ui.html chứ không sửa index.html/bundle.cjs sinh tự động.
- Ưu tiên tương thích JSON cũ, ghi changelog, tăng version khi phá vỡ API. Chạy node test.cjs và node build.js, kiểm tra hình ảnh thực tế. Bàn giao cả source và JSON.

## Render video (tùy chọn, cần cài công cụ ngoài)
Ví dụ bash trên Linux/macOS hoặc WSL:
```
node build.js
node render.cjs example.json frames 30
mkdir -p png
for f in frames/*.svg; do rsvg-convert -w 1920 -h 1080 "$f" -o "png/$(basename "$f" .svg).png"; done
ffmpeg -framerate 30 -i png/frame%06d.png -c:v libx264 -pix_fmt yuv420p silent.mp4
# Nếu voice.wav đã được chuẩn bị và khớp thời lượng:
ffmpeg -i silent.mp4 -i voice.wav -c:v copy -c:a aac -shortest final.mp4
```
Không tự coi video câm là video hoàn chỉnh. Kiểm tra kết quả có tiếng, thời lượng, font hỗ trợ tiếng Việt và bản quyền tài sản trước khi phát hành.

## V3 — API mở rộng
- `actor.rig`: góc độ (degree) `leftArm`, `rightArm` (vai), `leftLeg`, `rightLeg` (hông). Đây là rig một khớp mỗi chi, chưa có IK/khuỷu/gối độc lập. Tránh xoay tay đang cầm đạo cụ vì đạo cụ chưa gắn theo khớp.
- `actor.keyframes`: [{t:0,x:400,y:700,scale:1,leftArm:0},{t:1,x:500,leftArm:20}]. Nội suy tuyến tính theo thời gian cục bộ scene. Mỗi thuộc tính được nội suy riêng. Walk tự điều khiển góc chi, wave tự điều khiển tay trái.
- `actor.visemes`: [{start:0,end:0.2,shape:"A"}]. Các shape: rest,A,E,O,M,F. Thời gian tính từ đầu scene, khoảng trống là rest. Không thay đổi emotion khi nói. Nếu chỉ motion:talk thì miệng chạy chu kỳ giả lập, không phải lip-sync.
- `actor.blink:false` tắt chớp mắt tự động.
- `scene.camera`: {x:640,y:360,zoom:1,keyframes:[{t:0,zoom:1},{t:2,zoom:1.3}]}. Camera tác động toàn bộ scene kể cả chữ.
- `scene.transition`: {type:"fade" hoặc "slide",duration:0.4}. Chuyển từ frame cuối cảnh trước; nằm trong duration cảnh mới.
- `node build.js` sau mỗi thay đổi module; `node test.cjs` kiểm tra hồi quy.
- MP4: cài Node.js, Python, FFmpeg (PATH), `pip install -r requirements.txt` (CairoSVG có thể cần Cairo native trên Windows). `python export_video.py demo-v3.json demo.mp4 --fps 30 --width 1920 --audio narration.wav` (bỏ --audio nếu không có). Audio là track toàn video, được pad nếu ngắn và cắt theo độ dài video. Không tự tạo giọng đọc.
- Lip-sync: cài Rhubarb Lip Sync riêng, dùng WAV/OGG của đúng scene và đúng nhân vật: `python lip_sync.py project.json scene0.wav synced.json --scene 0 --actor 0`. Bộ phonetic là gần đúng, đặc biệt với tiếng Việt; kiểm tra và chỉnh cue thủ công. Có thể tự tạo cue JSON từ forced alignment khác. Không tuyên bố Rhubarb đã chạy nếu chưa cài.
- Giữ file references bất biến. Tài nguyên mới thêm vào module, video mới lưu JSON riêng. Kiểm tra render trực quan và audio trước khi xuất bản. V3 chưa có IK, editor keyframe đồ họa, hay TTS tích hợp.

## V3.1 — bổ sung (thay thế các mục cũ nếu mâu thuẫn)
- **Xuất video**: dùng `export_skia.py` (skia-python, không cần Cairo). `export_video.py`/cairosvg chỉ giữ để tương thích. Lệnh tập thường dùng `tools/make_episode.py`, không gọi trực tiếp.
  `python export_skia.py <project.json> <out.mp4> --fps 30 --width 1920 --audio narration.wav --subs subs.json [--workers N] [--start-sec S --dur-sec D]`
- **Chữ**: skia SVGDOM KHÔNG vẽ `<text>`, nên exporter tách thẻ `<text>` ra và vẽ lại bằng Montserrat Black (`channel-assets/`), có theo camera. Text có thêm `box` (màu nền chữ bo góc) và `fixed:true` (không theo camera). Chuyển cảnh slide chưa áp lên chữ.
- **Nhân vật** (`character()`): thêm `hairStyle` spiky|short|long|bun|none, `hat` coif|brim|tall|cap + `hatColor`, `beard` (màu), `dress` (váy/áo choàng dài), `outfit` hoodie|tunic, `belt`, `pants`. Nhân vật mới: thêm vào `cast` bằng tổ hợp các tham số này. Cần dáng khác hẳn thì thêm tham số hình học mới vào `character()` (giữ mặc định = hero).
- **Chuyển động**: `motion:"dance"` (dùng với pose 10) và `phase` (giây, lệch nhịp giữa các nhân vật).
- **Nền mới**: `medieval_street`, `town_square`; `studio` đã vẽ lại. Helper có viền mực: `R(x,y,w,h,fill,sw,r)`, `P(d,fill,sw)`, `E(cx,cy,rx,ry,fill,sw)`, `cobbles()`, `tudor()`, nằm cuối `backgrounds.js`. Nền mới nên có: trời/tường, mặt đất từ y≈575, viền mực 4–7px, màu phẳng, không dùng URL ngoài.
- **Props mới**: `stage`, `drum`, `banner` (gốc toạ độ = điểm chạm đất).
- **Miệng**: `tools/make_episode.py` sinh `visemes` theo ÂM LƯỢNG giọng (A/E/O khi to, M khi nhỏ). Không phải lip-sync âm vị.
- Sau mọi thay đổi: `node build.js && node test.cjs`, rồi render vài khung (`--dur-sec 2`) và tự xem ảnh.

## V3.2 / V3.3 — bổ sung
- **Đạo cụ**: có `keyframes` (x, y, scale, rotate), `rotate`, `flip`, `front:true` (vẽ sau actor, nằm trên actor). Hàm prop nhận `(t, p)`: t = thời gian cục bộ của cảnh + `p.phase`, p = object prop trong JSON. Nhờ đó đạo cụ tự chuyển động được (xem `props.emu`, `props.machine_gun`). Hàm prop cũ không tham số vẫn chạy.
- **Con vật/vật thể sống**: viết thành prop có `mode`, ví dụ `props.emu` (run: chân sải theo sin, thân nhún; peck: cổ cúi mổ; stand: cổ hơi lắc). Vẽ quay TRÁI làm mặc định. Con vật mới nên theo mẫu này.
- **Nhân vật**: `tabard` (áo khoác ngoài, màu), `weapon:"spear"` (pose 0/5/11), mũ `helmet` và `slouch`. Cast mới: soldier_modena, soldier_bologna, soldier_au, farmer.
- **Nền mới**: town_square_night, battlefield, museum, wheat_field, wheat_field_ruined. Helper: `LN(d,màu,w)`, `ink2(d,màu,w)` (nét có viền mực), `gum()` (cây bạch đàn), `wheatRows()`.
- **Lưu ý exporter**: `<text>` đặt BÊN TRONG prop sẽ không hiện, vì chữ được tách ra và vẽ lại mà không biết transform của prop. Chữ phải nằm trong `scene.texts`.
- **Lỗi hay gặp khi tự kiểm tra**: đạo cụ cầm tay che mặt; con vật chạy ngược hướng mặt; nhân vật vào cảnh trễ hơn lời đọc (cảnh có thể chỉ dài 2–3 giây, nên keyframe phải xong sớm); vũ khí bị đầu che (vẽ sau cùng, đặt cạnh người).
