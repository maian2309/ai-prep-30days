# Ngày 8 · NumPy và Jupyter

**Mục tiêu:** tính toán trên ma trận không cần vòng `for`, hiểu `shape`, `axis` và broadcasting, dùng notebook trong VS Code.
**Tài liệu:** [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html). Gõ lại ví dụ vào `../ly_thuyet/numpy_co_ban.ipynb`.

## Bài tập (60 điểm)

Hàm trong `np_utils.py`, phần thử nghiệm trong `ngay08.ipynb`.

1. **`diem_trong_so(diem, trong_so) -> np.ndarray` (15đ):** `diem` có shape (số SV, số môn), `trong_so` có shape (số môn,). Trả về điểm trung bình có trọng số của từng SV. Trọng số tổng khác 1 (sai số cho phép 1e-9) hoặc sai shape → `ValueError`. **Không dùng vòng `for`.**
2. **`chuan_hoa_z(x, axis=0) -> np.ndarray` (15đ):** `(x - mean) / std` theo cột; cột có `std == 0` thì trả 0 cho cả cột, không ra `nan`.
3. **Đo tốc độ (15đ):** tổng bình phương 10 triệu số bằng vòng `for` và bằng NumPy, đo bằng `time.perf_counter`. Ghi số giây mỗi cách và giải thích vì sao chênh lệch.
4. **Thao tác ma trận (15đ):** `np.random.default_rng(42)` tạo ma trận điểm 5 SV × 3 môn (số thực 0–10). Lấy hàng thứ 2 và cột cuối; dùng boolean mask chọn SV có trung bình > 7; dùng `argmax` tìm SV giỏi nhất từng môn.

## Câu hỏi kiểm tra (25 điểm)

1. `np.ndarray` khác Python list ở những điểm nào?
2. Ma trận shape (5, 3): `mean(axis=0)` và `mean(axis=1)` cho ra shape gì, ý nghĩa là gì?
3. Vì sao `(5, 3) + (3,)` chạy được nhưng `(5, 3) + (5,)` báo lỗi? Sửa thế nào để cộng được theo hàng?
4. Vì sao code vector hóa nhanh hơn vòng `for` nhiều lần?
5. Cố định seed (`default_rng(42)`) để làm gì? Vì sao quan trọng khi làm ML?

---

**Cách chạy:** kích hoạt venv ở thư mục gốc, mở `ngay08.ipynb` trong VS Code, chọn kernel `.venv`. Test nhanh hàm: `python np_utils.py` hoặc `pytest`.

**Nộp bài:** `tra_loi.md` và `nhat_ky.md` nằm cùng thư mục. Tuần 2 vẫn **không dùng AI để viết code**.
