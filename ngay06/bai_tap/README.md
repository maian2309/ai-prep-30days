# Ngày 6 · Lập trình hướng đối tượng, terminal, Git branch

**Mục tiêu:** thiết kế class có kiểm soát dữ liệu, dùng terminal, làm việc với branch và Pull Request.
**Bài giảng:** CS50P Lecture 8 (OOP), code mẫu trong `../ly_thuyet/`; MIT Missing Semester bài 1 (The Shell).

## Bài tập (60 điểm)

1. **`tai_khoan.py` (20đ):** class `TaiKhoan(chu_tk, so_du=0)`: `nap`, `rut` (≤ 0 hoặc rút quá số dư → `ValueError`), `so_du` chỉ đọc bằng `@property`, `lich_su` là list `(loai, so_tien)`, `str(tk)` → `"TK Nguyễn An: 1.500.000đ"`.
2. **`lop_hoc.py` (20đ):** `SinhVien(ma, ho_ten, diem)` có `diem_tb()`; `LopHoc` có `them` (trùng mã → `ValueError`), `tim(ma)` (không có → `None`), `xep_hang()`, `diem_tb_lop()`.
3. **`test_oop.py` (10đ):** ít nhất 6 test, có dùng `pytest.raises`.
4. **Git branch (10đ):** làm trên branch riêng, mở Pull Request, merge vào `main`; ghi link PR và sơ đồ `git log --oneline --graph` vào nhật ký.

## Câu hỏi kiểm tra (25 điểm)

1. Class và object khác nhau thế nào? Ví dụ ngoài đời.
2. `self` là gì? Vì sao method nào cũng có `self` đứng đầu?
3. Trong `TaiKhoan`, `@property` bảo vệ điều gì?
4. Branch trong Git là gì? Vì sao nhóm 3 người không nên cùng commit thẳng vào `main`?
5. Giải thích `pwd`, `ls -la`, `cd ..`, `mkdir -p a/b`, `mv a.txt b/`.

---

**Cách chạy:** kích hoạt venv ở thư mục gốc (`source .venv/Scripts/activate`), `cd` vào thư mục này rồi chạy `python <ten_file>.py` hoặc `pytest`.

**Nộp bài:** `tra_loi.md` (câu hỏi kiểm tra) và `nhat_ky.md` (nhật ký học) nằm cùng thư mục.
