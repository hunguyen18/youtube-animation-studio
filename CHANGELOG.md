# Changelog

## V1.3 (03/12/2026)
- Engine V3.3: đạo cụ có keyframes, rotate, flip, front và tự chuyển động (`(t, p)`); con vật `emu` (chạy/mổ/đứng); `machine_gun` (bắn có chớp lửa); `bucket`, `well`, `display_case`, `rope_barrier`.
- Nhân vật: `tabard`, `weapon: spear`, mũ `helmet`/`slouch`; cast `soldier_modena`, `soldier_bologna`, `soldier_au`, `farmer`.
- Nền: `town_square_night`, `battlefield`, `museum`, `wheat_field`, `wheat_field_ruined`.
- Thêm 2 ví dụ: `examples/cuoc-chien-cai-xo.story.json`, `examples/cuoc-chien-chim-emu.story.json`.
- Phát hành trên GitHub: README (hướng dẫn cho người) + INSTALL-FOR-CLAUDE.md (hướng dẫn cho Claude cài đặt).

## V1.2 (28/11/2026)
- Xuất MP4 bằng skia (`engine/export_skia.py`, `engine/stream.cjs`): chạy được trên Windows không cần Cairo, render song song, sub in cứng, chữ vẽ bằng Montserrat.
- `tools/make_episode.py`: story.json → giọng đọc (VieNeu-TTS / edge-tts) → thời lượng cảnh theo giọng thật → miệng nhép theo âm lượng → sub json/srt → −14 LUFS → MP4.
- Engine V3.1: kiểu tóc, mũ, râu, váy, áo tunic, thắt lưng, màu quần; 6 nhân vật phụ trung cổ; motion `dance` + `phase`; text `box`/`fixed`; nền `medieval_street`, `town_square`, `studio` mới; props `stage`, `drum`, `banner`.
- Ví dụ: `examples/pilot-dich-nhay-mua.story.json` (khoảng 30 giây).
- SKILL.md, workflow, story-format viết lại theo quy trình mới.

## V1.1
- Bản gốc: engine V3 (rig 1 khớp, visemes, camera, chuyển cảnh), xuất qua cairosvg.
