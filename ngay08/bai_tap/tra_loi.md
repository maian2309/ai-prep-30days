# Trả lời câu hỏi kiểm tra – Ngày 8

## Câu 1. `np.ndarray` khác Python list ở những điểm nào?

Trả lời:

- **Kiểu dữ liệu:** `ndarray` chỉ chứa một kiểu (`dtype`, ví dụ `int64`, `float64`); list chứa được nhiều kiểu lẫn lộn.
- **Bộ nhớ:** `ndarray` lưu giá trị liền nhau trong một khối nhớ; list lưu các con trỏ tới những đối tượng Python nằm rải rác → `ndarray` gọn hơn và tận dụng cache tốt hơn.
- **Phép toán:** `a * 2` với `ndarray` nhân từng phần tử; với list thì lặp lại list. `ndarray` hỗ trợ phép toán theo phần tử, broadcasting, đại số tuyến tính.
- **Tốc độ:** phép toán trên `ndarray` chạy bằng C (vector hóa), nhanh hơn vòng lặp Python nhiều lần.
- **Kích thước:** `ndarray` có `shape` cố định, nhiều chiều; list thay đổi độ dài dễ dàng (`append`), mảng nhiều chiều chỉ là list lồng nhau.

## Câu 2. Ma trận shape (5, 3): `mean(axis=0)` và `mean(axis=1)` cho ra shape gì, ý nghĩa là gì?

Trả lời:

- `mean(axis=0)` → shape **(3,)**: gộp theo trục hàng, lấy trung bình **mỗi cột** (ví dụ: trung bình từng đặc trưng trên 5 mẫu).
- `mean(axis=1)` → shape **(5,)**: gộp theo trục cột, lấy trung bình **mỗi hàng** (ví dụ: trung bình 3 đặc trưng của từng mẫu).

Quy tắc nhớ: trục nào được chỉ định thì trục đó **bị gộp mất**.

## Câu 3. Vì sao `(5, 3) + (3,)` chạy được nhưng `(5, 3) + (5,)` báo lỗi? Sửa thế nào để cộng được theo hàng?

Trả lời:

Broadcasting so sánh shape **từ phải sang trái**; hai chiều tương thích khi bằng nhau hoặc một trong hai bằng 1.

- `(5, 3) + (3,)`: `(3,)` được coi là `(1, 3)` → chiều cuối 3 = 3, chiều đầu 5 vs 1 → hợp lệ, vector được cộng vào từng hàng.
- `(5, 3) + (5,)`: chiều cuối 3 vs 5 → không bằng nhau, không bằng 1 → `ValueError`.

Cách sửa: đổi vector thành cột shape `(5, 1)` để mỗi giá trị cộng vào cả một hàng:

```python
A + b[:, np.newaxis]   # hoặc A + b.reshape(-1, 1)
```

## Câu 4. Vì sao code vector hóa nhanh hơn vòng `for` nhiều lần?

Trả lời:

- Vòng `for` đi qua trình thông dịch Python ở **từng phần tử**: đọc bytecode, kiểm tra kiểu, tạo đối tượng mới mỗi lần lặp.
- Code vector hóa chỉ gọi **một lần** xuống mã C đã biên dịch; vòng lặp chạy trong C trên vùng nhớ liền nhau, kiểu dữ liệu biết trước, không tạo đối tượng, tận dụng được SIMD và cache CPU.

Ví dụ thực tế: tổng bình phương 10 triệu số, vòng `for` ≈ 0,385 s, NumPy ≈ 0,041 s.

## Câu 5. Cố định seed (`default_rng(42)`) để làm gì? Vì sao quan trọng khi làm ML?

Trả lời:

Seed cố định làm bộ sinh số ngẫu nhiên cho ra **cùng một dãy số** mỗi lần chạy → kết quả **tái lập được**.

Quan trọng trong ML vì nhiều bước có yếu tố ngẫu nhiên: chia train/test, khởi tạo trọng số, xáo trộn dữ liệu, dropout, lấy mẫu. Cố định seed giúp:

- So sánh công bằng giữa các mô hình/tham số (khác biệt là do thay đổi của mình, không phải do may rủi).
- Debug dễ hơn vì lỗi lặp lại được.
- Người khác chạy lại và nhận cùng kết quả.

Lưu ý: nên đánh giá trên vài seed khác nhau để chắc kết quả không phụ thuộc vào một seed "may mắn".
