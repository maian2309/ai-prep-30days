# Trả lời câu hỏi kiểm tra – Ngày 6

## Câu 1. Class và object khác nhau thế nào? Cho một ví dụ ngoài đời.

Trả lời:

- **Class** là bản thiết kế (khuôn mẫu): nó mô tả một loại đối tượng có những dữ liệu gì (thuộc tính) và làm được gì (method). Bản thân class chưa phải là "một cái cụ thể".
- **Object** (instance) là một thực thể cụ thể được tạo ra từ class, có dữ liệu riêng của nó.

Ví dụ ngoài đời: **bản vẽ thiết kế một mẫu nhà** là class; **từng căn nhà thật** xây theo bản vẽ đó là object. Các căn nhà có chung cấu trúc nhưng mỗi căn có màu sơn, chủ nhà, địa chỉ riêng.

Trong code: `TaiKhoan` là class; `tk1 = TaiKhoan("An", 100)` và `tk2 = TaiKhoan("Bình", 500)` là hai object khác nhau, mỗi cái có chủ tài khoản và số dư riêng.

## Câu 2. `self` là gì? Vì sao method nào cũng có tham số `self` đứng đầu?

Trả lời:

`self` là **chính object đang gọi method**. Khi viết `tk.nap(500)`, Python thực chất chạy `TaiKhoan.nap(tk, 500)`, tức là tự động truyền object `tk` vào làm tham số đầu tiên, và tham số đó được đặt tên là `self`.

Method cần `self` để biết nó đang làm việc với object nào: `self._so_du += so_tien` sẽ cộng tiền vào đúng tài khoản `tk`, chứ không phải tài khoản khác. Nếu không có `self`, method không có cách nào đọc hay sửa dữ liệu riêng của từng object.

(`self` chỉ là tên quy ước, đặt tên khác vẫn chạy, nhưng mọi người đều dùng `self` cho dễ đọc.)

## Câu 3. Trong `TaiKhoan`, `@property` bảo vệ điều gì? Nếu `so_du` là thuộc tính thường thì ai đó có thể làm gì sai?

Trả lời:

`@property` biến `so_du` thành thuộc tính **chỉ đọc**: bên ngoài xem được `tk.so_du` nhưng không gán được (`tk.so_du = 999` báo `AttributeError`). Số dư thật nằm trong `self._so_du` và chỉ thay đổi qua `nap()` và `rut()`, là hai nơi có kiểm tra điều kiện (số tiền > 0, không rút quá số dư) và có ghi `lich_su`.

Nếu `so_du` là thuộc tính thường, ai đó có thể:

- Gán thẳng `tk.so_du = 1_000_000_000` để "tự in tiền" mà không qua `nap()`.
- Gán số âm `tk.so_du = -500`, phá vỡ quy tắc không được âm.
- Thay đổi số dư mà **không có dòng nào trong `lich_su`**, khiến lịch sử giao dịch không khớp với số dư thực tế.

Tóm lại, `@property` bảo vệ **tính đúng đắn** của dữ liệu: mọi thay đổi số dư đều phải đi qua cửa có kiểm tra.

## Câu 4. Branch trong Git là gì? Vì sao nhóm 3 người không nên cùng commit thẳng vào `main`?

Trả lời:

**Branch** (nhánh) là một dòng phát triển riêng trong cùng repository. Về kỹ thuật, branch chỉ là một con trỏ trỏ tới một commit; khi commit trên branch đó, con trỏ tiến lên mà không ảnh hưởng tới các branch khác. Nhờ vậy mỗi người có thể làm tính năng của mình độc lập, xong rồi mới gộp (merge) vào `main`.

Nhóm 3 người không nên cùng commit thẳng vào `main` vì:

- **Dễ xung đột**: ba người cùng sửa một chỗ, ai push sau sẽ phải xử lý conflict liên tục, dễ ghi đè mất code của người khác.
- **`main` dễ bị hỏng**: code đang làm dở hoặc còn lỗi đi thẳng vào nhánh chính, cả nhóm kéo về đều bị lỗi theo.
- **Không có bước review**: làm trên branch rồi mở Pull Request thì người khác được đọc, góp ý, chạy test trước khi merge.
- **Lịch sử rối, khó quay lại**: mỗi tính năng nằm gọn trên một branch thì dễ theo dõi, dễ bỏ hoặc hoàn tác nếu cần.

Cách làm chuẩn: mỗi người tạo branch riêng (`git switch -c ten-tinh-nang`), commit trên đó, push lên và mở Pull Request để merge vào `main`.

## Câu 5. Giải thích 5 lệnh: `pwd`, `ls -la`, `cd ..`, `mkdir -p a/b`, `mv a.txt b/`.

Trả lời:

| Lệnh | Ý nghĩa |
|---|---|
| `pwd` | *print working directory*: in ra đường dẫn đầy đủ của thư mục đang đứng. |
| `ls -la` | Liệt kê nội dung thư mục hiện tại: `-l` hiện dạng chi tiết (quyền, chủ sở hữu, dung lượng, ngày sửa), `-a` hiện cả file/thư mục ẩn (tên bắt đầu bằng `.`, ví dụ `.git`). |
| `cd ..` | Di chuyển lên thư mục cha (một cấp phía trên). |
| `mkdir -p a/b` | Tạo thư mục `a` và thư mục con `b` bên trong nó. `-p` cho phép tạo luôn các thư mục cha còn thiếu, và không báo lỗi nếu thư mục đã tồn tại. |
| `mv a.txt b/` | Di chuyển file `a.txt` vào trong thư mục `b`. (`mv` cũng dùng để đổi tên, ví dụ `mv a.txt c.txt`.) |
