# Ngày 3 · List, dict, tuple, set

**Mục tiêu:** chọn đúng cấu trúc dữ liệu, thao tác thành thạo, hiểu mutable và immutable.
**Tài liệu:** [Python Tutorial – Data Structures](https://docs.python.org/3/tutorial/datastructures.html) mục 5.1–5.6.

## Bài tập (60 điểm)

Bài 1–3 và 5 trong `cau_truc.py`:

1. **`dem_tu(van_ban: str) -> dict[str, int]` (15đ):** không phân biệt hoa thường, bỏ dấu câu `.,!?;:`, tách theo khoảng trắng. `dem_tu("Học, học nữa, HỌC mãi!") == {"học": 3, "nữa": 1, "mãi": 1}`.
2. **`top_k(dem, k) -> list[tuple[str, int]]` (10đ):** k từ nhiều nhất; bằng nhau thì theo chữ cái.
3. **`gop_khong_trung(a, b) -> list` (10đ):** gộp, bỏ trùng, giữ thứ tự xuất hiện đầu tiên. `gop_khong_trung([3, 1, 3], [2, 1]) == [3, 1, 2]`.
4. **`danh_ba.py` (15đ):** menu thêm/sửa/xóa/tìm/liệt kê/thoát, lưu trong dict `tên → số`. Tìm theo một phần tên, không phân biệt hoa thường. Sai lựa chọn hay tên không có thì báo, không crash.
5. **`nhom_theo_chu_dau(ds) -> dict[str, list[str]]` (10đ):** nhóm theo chữ cái đầu (viết hoa), mỗi nhóm sắp xếp tăng dần, bỏ chuỗi rỗng.

## Câu hỏi kiểm tra (25 điểm)

1. List và tuple khác nhau ở điểm nào quan trọng nhất? Khi nào nên dùng tuple?
2. Sau `a = [1, 2]; b = a; b.append(3)` thì `a` là gì? Làm sao để `b` là bản sao độc lập?
3. Vì sao list không làm key của dict được, còn tuple thì được?
4. `x in ...` trên list và trên set 1 triệu phần tử khác nhau thế nào về tốc độ? Vì sao?
5. Viết list comprehension tạo bình phương các số chẵn từ 0 đến 20, giải thích từng phần.

---

**Cách chạy:** kích hoạt venv ở thư mục gốc (`source .venv/Scripts/activate`), `cd` vào thư mục này rồi chạy `python <ten_file>.py`.

**Nộp bài:** `tra_loi.md` (câu hỏi kiểm tra) và `nhat_ky.md` (nhật ký học) nằm cùng thư mục.
