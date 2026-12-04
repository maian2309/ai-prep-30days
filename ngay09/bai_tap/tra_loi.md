# Trả lời câu hỏi kiểm tra – Ngày 9

## Câu 1. `loc` và `iloc` khác nhau thế nào? Mỗi loại một ví dụ trên Titanic.

Trả lời:

- **`loc`** chọn dữ liệu theo **nhãn**: tên index và tên cột. Khi cắt khoảng, `loc` lấy **cả hai đầu**.
- **`iloc`** chọn dữ liệu theo **vị trí số** (0, 1, 2…), giống list trong Python. Khi cắt khoảng, `iloc` **không lấy phần tử cuối**.

Lưu ý: index của `df` đang là 0, 1, 2… nên `df.loc[0, "Name"]` và `df.iloc[0, 3]` cho cùng kết quả (`Braund, Mr. Owen Harris`). Nếu đổi index, ví dụ `df.set_index("PassengerId")`, thì `loc[0]` sẽ báo lỗi vì không còn nhãn 0, còn `iloc[0]` vẫn lấy hàng đầu tiên.

## Câu 2. `Series` và `DataFrame` khác nhau thế nào?

Trả lời:

- **`Series`** là **một chiều**: một dãy giá trị có index, giống **một cột**. Ví dụ: `df["Age"]`.
- **`DataFrame`** là **hai chiều**: một bảng gồm nhiều hàng và nhiều cột. Mỗi cột của DataFrame là một Series. Ví dụ: `df` hoặc `df[["Name", "Age"]]`.

Dễ nhầm nhất là dấu ngoặc: `df["Age"]` (một cặp ngoặc) trả về **Series**, còn `df[["Age"]]` (hai cặp ngoặc, truyền vào một list) trả về **DataFrame** chỉ có một cột.

## Câu 3. `map` và `apply` khác nhau thế nào?

Trả lời:

- **`map`** dùng cho **Series**: biến đổi **từng giá trị** của một cột. Có thể truyền vào một hàm hoặc một dict.
  ```python
  df["Sex"].map({"male": 0, "female": 1})   # đổi chữ thành số
  ```
- **`apply`** dùng được cho cả **DataFrame**: chạy một hàm lên **từng hàng** (`axis="columns"`) hoặc **từng cột** (`axis="index"`). Vì vậy hàm có thể dùng nhiều cột cùng lúc.
  ```python
  df.apply(lambda row: row["SibSp"] + row["Parch"] + 1, axis="columns")   # kích thước gia đình
  ```

Tóm lại: chỉ cần biến đổi một cột thì dùng `map`. Cần kết hợp nhiều cột trong một hàng thì dùng `apply`.

## Câu 4. Giải thích từng bước Pandas làm gì khi chạy `df[df["Age"] > 30]`.

Trả lời:

1. `df["Age"]`: lấy cột `Age` ra thành một **Series** gồm 891 giá trị.
2. `df["Age"] > 30`: so sánh từng giá trị với 30, tạo ra một **Series True/False** cũng dài 891 phần tử. Ô tuổi bị trống (NaN) so sánh luôn ra **False**.
3. `df[...]`: dùng Series True/False đó làm "mặt nạ" (boolean mask). Pandas ghép theo index và **chỉ giữ lại các hàng True**.
4. Kết quả là một **DataFrame mới** (305 hàng, đủ 12 cột) gồm những hành khách trên 30 tuổi. `df` gốc không bị thay đổi.

## Câu 5. Vì sao `df["Age"].mean()` vẫn ra số dù cột có ô trống? Điều này có thể gây hiểu lầm thế nào?

Trả lời:

**Vì sao vẫn ra số:** mặc định các hàm thống kê của Pandas có `skipna=True`, tức là **tự bỏ qua ô trống (NaN)**. Vì vậy `mean()` chỉ tính trên **714 người có tuổi** và ra **29,70**, không phải trên cả 891 người. Nếu viết `df["Age"].mean(skipna=False)` thì kết quả là `NaN`.

**Có thể gây hiểu lầm:**
- Người đọc dễ tưởng 29,70 là tuổi trung bình của **toàn bộ 891 hành khách**, trong khi thật ra có **177 người (khoảng 20%) bị bỏ qua**.
- Những người thiếu tuổi không phân bố đều: **136/177 người ở hạng 3**. Vì vậy trung bình tính được thiếu nhiều khách hạng 3 và có thể **không đại diện** cho cả tàu.
- Nếu xử lý ô trống sai, ví dụ điền 0 bằng `fillna(0)`, trung bình sẽ tụt xuống **23,80**, sai lệch hẳn.

Vì vậy, khi báo cáo số trung bình, nên ghi rõ tính trên bao nhiêu người, ví dụ: "tuổi trung bình 29,70 (trên 714/891 người có dữ liệu tuổi)".
