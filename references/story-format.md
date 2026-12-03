# Định dạng story.json

```json
{
  "title": "Tên tập",
  "voice": "Hải Đăng",
  "tts": "vieneu",
  "pause": 0.3,
  "scenes": [
    {
      "background": "studio",
      "transition": {"type": "fade", "duration": 0.4},
      "camera": {"keyframes": [{"t": 0, "zoom": 1, "x": 640, "y": 360}, {"t": 6, "zoom": 1.1, "x": 560, "y": 380}]},
      "props": [{"id": "desk", "x": 640, "y": 600, "scale": 1}],
      "actors": [{"id": "hero", "x": 430, "y": 700, "scale": 0.95, "pose": 1, "emotion": 0}],
      "texts": [{"x": 640, "y": 70, "text": "Strasbourg, 1518", "size": 40, "color": "#ffffff", "box": "#1b1a1d", "fixed": true}],
      "speaker": 0,
      "hold": 0.5,
      "lines": ["Câu đọc thứ nhất.", "Câu đọc thứ hai."]
    }
  ]
}
```

## Trường cấp tập
| Trường | Ý nghĩa |
|---|---|
| `voice` | Tên giọng VieNeu (vd "Hải Đăng", "Thiện Minh", "Adam bựa", "Trúc Ly") hoặc với edge: "nam"/"nu"/"vi-VN-NamMinhNeural" |
| `tts` | `vieneu` (mặc định nếu có VieNeu) hoặc `edge` |
| `pause` | Giây nghỉ giữa 2 câu (mặc định 0.35) |

## Trường cấp cảnh (ngoài trường engine)
| Trường | Ý nghĩa |
|---|---|
| `lines` | Danh sách câu đọc của cảnh. Bỏ trống = cảnh chỉ có hình (dùng `hold`) |
| `speaker` | Chỉ số actor (trong `actors`) nhép miệng theo giọng. Bỏ đi = không ai nhép |
| `hold` | Giây giữ thêm sau lời (hoặc độ dài cảnh không lời) |
| KHÔNG ghi `duration` | `build` tự tính theo giọng thật |

## Toạ độ
Khung 1280×720. Actor: `x` = tâm thân, `y` ≈ chân (700 là đứng trên nền đất ở y≈575–720), `scale` 0.5–1 (cảnh đông người khoảng 0.55–0.65; người dẫn chuyện khoảng 0.95). Thứ tự trong `actors` = thứ tự lớp (sau ở trên). Props nằm sau actor. Chữ nằm trên cùng.

## Actor
`id`, `x`, `y`, `scale`, `pose`, `emotion`, `flip` (quay mặt), `motion`, `phase` (lệch nhịp cho dance/bob), `speed` (px/s cho walk), `keyframes` (`[{t,x,y,scale,leftArm,rightArm,leftLeg,rightLeg}]`), `blink:false`.
Ghi đè ngoại hình: `shirt`, `hair`, `skin`, `bag`, `pants`, `dress`, `belt`, `beard`, `hat` (coif/brim/tall/cap), `hatColor`, `hairStyle` (spiky/short/long/bun/none), `outfit` (hoodie/tunic), `glasses`, `backpack`. Màu phải là `#RRGGBB` đủ 6 ký tự.

**Pose**: 0 đứng · 1 giải thích · 2 chỉ trái · 3 chỉ phải · 4 suy nghĩ · 5 khoanh tay · 6 chào · 7 cầm laptop · 8 đọc sách · 9 ngạc nhiên · 10 ăn mừng/giơ tay · 11 đi bộ
**Emotion**: 0 vui · 1 bình thường · 2 suy nghĩ · 3 bất ngờ · 4 buồn · 5 giận · 6 bối rối · 7 hào hứng
**Motion**: `talk` (miệng giả lập, nên dùng `speaker` thay vào) · `bob` · `walk` (+`speed`, pose 11) · `wave` · `dance` (dùng pose 10 + `phase` khác nhau cho từng người)

**Cast có sẵn**: `hero` (dẫn chuyện) · `friend` · `teacher` · `expert` · `troffea` (phụ nữ trung cổ khăn trùm) · `villager_man` (mũ rộng vành, râu) · `villager_woman` (tóc dài) · `villager_old` (mũ nồi, râu bạc) · `official` (quan chức mũ cao, áo choàng) · `musician` (tóc búi) · `soldier_modena` / `soldier_bologna` (lính trung cổ mũ sắt, áo khoác ngoài, giáo) · `soldier_au` (lính Úc 1930, mũ rộng vành) · `farmer` (nông dân mũ rơm)
Nhân vật lặp lại cùng `id` thì dùng ghi đè ngoại hình (vd đổi `shirt`, `hair`) để tạo người khác.

**Nền**: `white` · `studio` (phòng người dẫn chuyện) · `classroom` · `office` · `city` · `park` · `tech` · `medieval_street` (phố cổ châu Âu) · `town_square` (quảng trường có cờ dây) · `town_square_night` · `battlefield` (đồi cỏ, lâu đài xa) · `museum` (bảo tàng) · `wheat_field` / `wheat_field_ruined` (cánh đồng lúa mì nước Úc, bình thường / bị phá)
**Props**: `desk` · `laptop` · `book` · `board` · `stage` · `drum` · `banner` · `bucket` · `well` · `display_case` · `rope_barrier` · `emu` (con vật, `mode`: run/peck/stand) · `machine_gun` (`mode: "fire"` = chớp lửa)

## Prop (đạo cụ)
`id`, `x`, `y` (điểm chạm đất), `scale`, `rotate` (độ), `flip` (lật ngang), `front: true` (vẽ TRƯỚC nhân vật, dùng cho vật được cầm/ôm), `keyframes` (`[{t, x, y, scale, rotate}]`, để di chuyển), `mode` và `phase` (cho đạo cụ có chuyển động như `emu`, `machine_gun`).
Vật được nhân vật "cầm": đặt `front: true`, tọa độ ở ngang tay. Ví dụ tư thế 0 với actor ở (x, 700) scale k: tay ở y ≈ 700 + (394 − 580)·k. KHÔNG để đạo cụ che mặt.
Con vật hay đạo cụ di chuyển: `keyframes` x/y. Hướng mặt phải khớp hướng chạy (mặc định quay TRÁI; chạy sang phải thì `flip: true`).

## Camera & chuyển cảnh
`camera.keyframes`: `[{t, zoom, x, y}]`. (x,y) là điểm nhìn trong khung 1280×720; zoom 1–1.3 là hợp lý. Chữ thường bị zoom theo camera; nhãn, tiêu đề thì đặt `"fixed": true`.
`transition`: `{"type": "fade"|"slide", "duration": 0.4}`, tính trong thời lượng của cảnh mới.
