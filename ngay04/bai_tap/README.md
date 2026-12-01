# Ngày 4 · Xử lý lỗi, module, pip, venv

**Mục tiêu:** chương trình không crash vì dữ liệu xấu, tách code thành module, cài thư viện trong môi trường ảo.
**Bài giảng:** CS50P Lecture 3 (Exceptions) + Lecture 4 (Libraries), code mẫu trong `../ly_thuyet/`.

## Bài tập (60 điểm)

1. **`an_toan.py` – `nhap_so_nguyen(loi_nhac, nho_nhat, lon_nhat) -> int` (10đ):** hỏi lại tới khi nhập số nguyên trong khoảng; mỗi lần sai in lý do cụ thể.
2. **`an_toan.py` – `chia_an_toan(a, b) -> float` (10đ):** `b == 0` → `ValueError("Không thể chia cho 0")`; không phải số → `TypeError`.
3. **Module (15đ):** `tien_ich.py` chứa `xep_loai`, `la_nam_nhuan`, `dem_tu`; `main.py` import và chạy thử. Mỗi file có `if __name__ == "__main__":`.
4. **`github_info.py` + venv (15đ):** dùng `requests` gọi `https://api.github.com/users/<username>` (username từ `sys.argv`), in tên, số repo public, ngày tạo. Xử lý: thiếu tham số, 404, mất mạng/timeout.
5. **`.gitignore` (10đ):** giải thích vì sao phải bỏ qua `.venv/`, `__pycache__/`, `.env`.

## Câu hỏi kiểm tra (25 điểm)

1. `try / except / else / finally` chạy theo thứ tự nào? Khi nào cần `finally`?
2. Vì sao không nên viết `except:` trống?
3. venv giải quyết vấn đề gì?
4. `if __name__ == "__main__":` dùng để làm gì?
5. `import math` và `from math import sqrt` khác nhau thế nào? Cách nào dễ trùng tên hơn?

---

**Cách chạy:** kích hoạt venv ở thư mục gốc (`source .venv/Scripts/activate`), `cd` vào thư mục này rồi chạy `python <ten_file>.py`.

**Nộp bài:** `tra_loi.md` (câu hỏi kiểm tra) và `nhat_ky.md` (nhật ký học) nằm cùng thư mục.
