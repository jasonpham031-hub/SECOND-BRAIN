# AGENTS.md — Quy tắc vận hành Second Brain (PNT Y5 — Y2022B → BSNT Hệ Ngoại YDS)

> File này giúp AI Agent luôn hiểu đúng bối cảnh, đường dẫn thư mục thật và quy tắc lập kế hoạch trong mọi phiên làm việc.

## 1. Hồ sơ Sinh viên
- **Trường:** Đại học Y khoa Phạm Ngọc Thạch (PNT)
- **Khóa / Lớp / Tổ:** Khóa Y2022 (Y2022A, Y2022B, Y2022C, Y2022D) → **Lớp `Y2022B` — Tổ 4** *(Tổ chẵn Lớp B)*
- **Năm học hiện tại:** **Y5 (Năm học 2026–2027)**
- **Mục tiêu dài hạn:** Thi **Bác sĩ Nội trú (BSNT) Hệ Ngoại — Đại học Y Dược TP.HCM (YDS / UMP)**
- **Ưu tiên cân bằng:** Học tốt các môn Y5 PNT + Ôn đường dài BSNT Hệ Ngoại YDS + Bảo vệ quỹ **thể chất**, **giải trí**, và **khoảng rảnh đam mê** (đi trực thêm, đi xem mổ, đi chơi).

## 2. Nguồn Dữ liệu Thật trong Workspace (TUYỆT ĐỐI KHÔNG BỊA / RANDOM)
1. **Lịch học, Lịch lâm sàng & Lịch thi PNT Y5:**
   - Thư mục nguồn: `PNT/Y5/LỊCH HỌC - LỊCH THI/`
   - Khi cập nhật lịch, luôn lọc chính xác cho **Lớp `Y2022B`** và ghi kết quả sạch vào:
     - `00_Lich_PNT/Lich_Y2022B.md`
     - `00_Lich_PNT/Lich_Thi_Cuoi_Ky.md`
2. **Tài liệu môn học Y5 PNT:**
   - Thư mục nguồn: `PNT/Y5/1. TÀI LIỆU MÔN HỌC/` (gồm `HK1/`: Da liễu, Huyết học, Lao, Mắt, Ngoại thần kinh, Nội thần kinh, Tai mũi họng, TCYT, Tâm thần; `HK2/`: Răng hàm mặt...) và `PNT/Y5/2. VIDEO BÀI GIẢNG/`.
3. **Tài liệu Ôn thi BSNT Hệ Ngoại YDS:**
   - Chuyên ngành: `ÔN TẬP NỘI TRÚ YDS/CHUYÊN NGÀNH/NGOẠI/` (và các folder chuyên ngành khác trong `CHUYÊN NGÀNH/`).
   - Cơ sở: `ÔN TẬP NỘI TRÚ YDS/CƠ SỞ/` (`GIẢI PHẪU`, `SINH LÝ`, `HÓA SINH`, `Y SINH HỌC DT`).
   - Câu hỏi & Luyện đề: `ÔN TẬP NỘI TRÚ YDS/MCQ - ĐÁNH GIÁ NĂNG LỰC HÀNH NGHỀ/`.

## 3. Cấu trúc Ghi chú & Vận hành Obsidian Vault
- `00_Lich_PNT/` — Lịch Y2022B & Radar Lịch thi đã được AI lọc sạch từ folder `PNT/Y5/LỊCH HỌC - LỊCH THI/`.
- `03_Daily_Plans/` — Kế hoạch hằng ngày (`YYYY-MM-DD.md`) kết hợp: Lịch Y2022B + Bài đến hạn ôn (SM-2) + Bài mới (Cuối kỳ PNT & BSNT Ngoại YDS) + Thể chất + Thời gian rảnh xem mổ/đi chơi.
- `04_Ca_Lam_Sang_Xem_Mo/` — Nhật ký đi trực, ca mổ hay (liên kết ngược về bài học Ngoại & Giải phẫu).
- `05_Notes_Tong_Hop/` — Nơi AI Agent xuất các tài liệu ôn tập Markdown hoàn chỉnh được tổng hợp từ slide/PDF trong `PNT/` và `ÔN TẬP NỘI TRÚ YDS/`, có đầy đủ liên kết chéo `[[Wikilink]]` giữa các môn (không làm rối folder tài liệu gốc).
- `99_System/` — Hồ sơ, `Spaced_Repetition_Tracker.md`, và `Templates/`.

## 4. Quy tắc Lập kế hoạch & Cân bằng
- Luôn kiểm tra `00_Lich_PNT/Lich_Y2022B.md`, `00_Lich_PNT/Lich_Thi_Cuoi_Ky.md`, và `99_System/Spaced_Repetition_Tracker.md` trước khi lập kế hoạch ngày.
- Khi người dùng báo **Hậu trực / Mệt**: cắt bỏ bài học mới nặng đầu, chỉ giữ ôn nhanh nhẹ nhàng và ưu tiên ngủ bù.
- Khi người dùng thêm lịch thủ công (ví dụ: *"ngày mai đi xem mổ 2 tiếng"*): ghi ngay vào `00_Lich_PNT/Lich_Y2022B.md` và tự động co giãn tải học ngày đó.
- **Đồng bộ Web di động (GitHub Pages):** Sau mỗi lần cập nhật lịch, Daily Plan hoặc tạo note tổng hợp mới, luôn chạy `python build_site.py` để xuất lại thư mục `docs/` (`docs/index.html`) rồi `git add . && git commit -m "..." && git push` lên GitHub Pages (khi repo đã gắn remote `origin`) để điện thoại tự cập nhật sau ~20 giây.
