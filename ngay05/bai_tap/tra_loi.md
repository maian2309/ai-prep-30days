# Trả lời câu hỏi kiểm tra – Ngày 5

## Câu 1. Vì sao nên dùng `with open(...)` thay vì tự gọi `open` và `close`?

Trả lời:

`with` **tự động đóng file** khi ra khỏi khối, kể cả khi bên trong xảy ra lỗi. Nếu tự gọi `open` rồi `close`, mà giữa chừng có lỗi (ví dụ `float("tám")` báo `ValueError`) thì dòng `close()` không bao giờ chạy, file bị giữ mở. Hậu quả: dữ liệu ghi có thể chưa được lưu hết xuống đĩa, và trên Windows file bị khóa, không xóa hay mở lại được.

Muốn an toàn mà không dùng `with` thì phải viết `try / finally` để `close()`, dài hơn và dễ quên. `with` gọn hơn, làm đúng việc đó.

```python
with open("diem.csv", encoding="utf-8", newline="") as f:
    noi_dung = f.read()
# ra khỏi khối with, f đã tự đóng
```

## Câu 2. Chế độ mở file `"r"`, `"w"`, `"a"` khác nhau ra sao? Mở `"w"` một file đang có dữ liệu thì điều gì xảy ra?

Trả lời:

- `"r"` (read, mặc định): chỉ đọc. File không tồn tại thì báo `FileNotFoundError`.
- `"w"` (write): ghi mới. File chưa có thì tạo mới; file đã có thì **xóa sạch nội dung cũ** rồi ghi từ đầu.
- `"a"` (append): ghi nối vào **cuối** file, giữ nguyên nội dung cũ. File chưa có thì tạo mới.

Mở `"w"` một file đang có dữ liệu thì toàn bộ dữ liệu cũ **mất ngay lúc mở**, kể cả khi chưa ghi gì vào. Vì vậy `ghi_ket_qua` dùng `"w"` để mỗi lần chạy tạo lại `ket_qua.csv` từ đầu, còn muốn ghi thêm nhật ký thì dùng `"a"`.

## Câu 3. `csv.reader` và `csv.DictReader` khác nhau thế nào?

Trả lời:

- `csv.reader`: mỗi dòng là một **list**, lấy giá trị theo vị trí: `dong[1]`. Dòng tiêu đề cũng được đọc như một dòng dữ liệu, phải tự bỏ qua bằng `next(reader)`.
- `csv.DictReader`: tự lấy dòng đầu làm tên cột, mỗi dòng sau là một **dict**, lấy giá trị theo tên: `dong["toan"]`.

`DictReader` dễ đọc hơn và không bị sai khi thứ tự cột trong file thay đổi. Dòng thiếu cột thì các cột thiếu có giá trị `None`, nên trong `doc_bang_diem` phải bắt thêm `TypeError` khi gọi `float(None)`.

```python
# csv.reader
for dong in csv.reader(f):     # ['Nguyễn An', '8', '7.5', '9']
    toan = dong[1]

# csv.DictReader
for dong in csv.DictReader(f): # {'ho_ten': 'Nguyễn An', 'toan': '8', ...}
    toan = dong["toan"]
```

Lưu ý: cả hai đều trả về giá trị dạng **chuỗi**, muốn tính toán phải tự đổi sang `float`.

## Câu 4. Một bộ test tốt cần kiểm tra những loại trường hợp nào? Cho ví dụ với `xep_loai`.

Trả lời:

Một bộ test tốt cần có:

1. **Trường hợp bình thường**: giá trị điển hình của từng nhánh.
2. **Trường hợp biên**: đúng tại mốc chuyển và sát mốc, nơi dễ sai `>` với `>=` nhất.
3. **Trường hợp không hợp lệ**: dữ liệu sai, ngoài phạm vi.
4. **Trường hợp đặc biệt**: rỗng, 0, giá trị lớn nhất/nhỏ nhất.

Ví dụ với `xep_loai`:

```python
def test_xep_loai_binh_thuong():
    assert xep_loai(9.5) == "Xuất sắc"
    assert xep_loai(7.0) == "Khá"

def test_xep_loai_bien_5():
    assert xep_loai(5.0) == "Trung bình"   # đúng mốc
    assert xep_loai(4.99) == "Yếu"         # sát dưới mốc

def test_xep_loai_khong_hop_le():
    assert xep_loai(-1) == "Không hợp lệ"
    assert xep_loai(10.5) == "Không hợp lệ"

def test_xep_loai_bien_0_va_10():
    assert xep_loai(0) == "Yếu"
    assert xep_loai(10) == "Xuất sắc"
```

Mỗi test nên kiểm tra **một ý** và có tên mô tả rõ, để khi test hỏng là biết ngay sai ở đâu.

## Câu 5. Đường dẫn tương đối và tuyệt đối khác nhau thế nào? Vì sao cùng một script chạy được ở thư mục này nhưng báo `FileNotFoundError` ở thư mục khác?

Trả lời:

- **Đường dẫn tuyệt đối**: ghi đầy đủ từ gốc ổ đĩa, ví dụ `E:\AI\ai-prep-30days\ngay05\bai_tap\diem.csv`. Chạy ở đâu cũng trỏ đúng một file, nhưng mang sang máy khác là sai.
- **Đường dẫn tương đối**: tính từ **thư mục làm việc hiện tại** (thư mục đang đứng trong terminal, xem bằng `os.getcwd()`), **không phải** thư mục chứa file `.py`. Ví dụ `"diem.csv"`.

Trong `bang_diem.py` có `doc_bang_diem("diem.csv")`:

- Đứng ở `ngay05/bai_tap` rồi chạy `python bang_diem.py`: Python tìm `ngay05/bai_tap/diem.csv`, có file nên chạy được.
- Đứng ở `ngay05` rồi chạy `python bai_tap/bang_diem.py`: Python tìm `ngay05/diem.csv`, không có nên báo `FileNotFoundError`.

Cách sửa: tạo đường dẫn dựa vào vị trí của chính file script:

```python
from pathlib import Path

THU_MUC = Path(__file__).parent
ds = doc_bang_diem(THU_MUC / "diem.csv")
```
