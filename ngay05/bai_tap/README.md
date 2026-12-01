# Ngày 5 · Đọc/ghi file, kiểm thử với pytest

**Mục tiêu:** đọc và ghi CSV/JSON có tiếng Việt, bỏ qua dữ liệu lỗi có kiểm soát, viết test tự động.
**Bài giảng:** CS50P Lecture 5 (Unit Tests) + Lecture 6 (File I/O), code mẫu trong `../ly_thuyet/`.

## Bài tập (60 điểm)

1. **`test_tien_ich.py` (15đ):** ít nhất 10 test cho `xep_loai`, `la_nam_nhuan`, `dem_tu`, có trường hợp biên (5.0, -1, 10.5, năm 1900, chuỗi rỗng).
2. **`bang_diem.py` (25đ):** đọc `diem.csv` (`ho_ten,toan,van,anh`, ≥ 8 dòng, có dòng thiếu điểm và dòng điểm là chữ):
   - `doc_bang_diem(duong_dan)`: bỏ qua dòng lỗi, in cảnh báo kèm số dòng.
   - `tinh_ket_qua(ds)`: thêm `diem_tb` (2 chữ số) và `xep_loai`.
   - Ghi `ket_qua.csv` sắp giảm dần theo `diem_tb`, UTF-8.
3. **JSON (10đ):** `luu_json` và `doc_json`, tiếng Việt đọc được (`ensure_ascii=False`).
4. **`test_bang_diem.py` (10đ):** dùng fixture `tmp_path` tạo CSV giả, kiểm tra cả dòng lỗi lẫn dòng đúng.

## Câu hỏi kiểm tra (25 điểm)

1. Vì sao nên dùng `with open(...)`?
2. Chế độ `"r"`, `"w"`, `"a"` khác nhau ra sao? Mở `"w"` một file đang có dữ liệu thì sao?
3. `csv.reader` và `csv.DictReader` khác nhau thế nào?
4. Một bộ test tốt cần kiểm tra những loại trường hợp nào?
5. Đường dẫn tương đối và tuyệt đối khác nhau thế nào? Vì sao script chạy được ở thư mục này nhưng lỗi ở thư mục khác?

---

**Cách chạy:** kích hoạt venv ở thư mục gốc (`source .venv/Scripts/activate`), `cd` vào thư mục này rồi chạy `python <ten_file>.py` hoặc `pytest`.

**Nộp bài:** `tra_loi.md` (câu hỏi kiểm tra) và `nhat_ky.md` (nhật ký học) nằm cùng thư mục.
