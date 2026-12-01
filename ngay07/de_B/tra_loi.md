# Kiểm tra tuần 1 – Đề B – Phần B: Lý thuyết (20 điểm, 5 điểm/câu)

Trả lời ngắn, bằng lời của bạn.

## Câu 1. `==` và `is` khác nhau thế nào? Vì sao khi so sánh với `None` nên viết `is None`?

Trả lời:

- `==` so sánh **giá trị**: hai đối tượng có "bằng nhau" không (gọi `__eq__`). `is` so sánh **danh tính**: hai biến có trỏ tới **cùng một đối tượng** trong bộ nhớ không (cùng `id()`).
- Ví dụ: `[1, 2] == [1, 2]` là `True`, nhưng `[1, 2] is [1, 2]` là `False` vì đó là hai list khác nhau.
- `None` là singleton, cả chương trình chỉ có đúng một đối tượng `None`, nên `is None` luôn chính xác. Còn `== None` có thể bị một class tự định nghĩa `__eq__` làm sai (ví dụ trả về `True` hoặc trả về mảng như numpy). `is` cũng nhanh hơn và là quy ước của PEP 8.

## Câu 2. Trong bài này bạn lưu mỗi bản ghi chấm công bằng gì (dict, tuple hay class)? Vì sao chọn như vậy?

Trả lời:

Mỗi bản ghi là một **dict**, ví dụ `{"ngay": date, "ma_nv": "NV01", "ho_ten": ..., "gio_vao": time, "gio_ra": time, "so_gio": 9.17}`. Lý do:

- Đề yêu cầu `doc_cham_cong` trả về `list[dict]`.
- Truy cập bằng tên trường (`bg["so_gio"]`) dễ đọc hơn tuple (`bg[5]`), không phải nhớ thứ tự cột.
- Ghép tự nhiên với `csv` và với `json.dump` khi xuất báo cáo, lại dễ thêm trường mới (như `so_gio`).
- Bài nhỏ nên chưa cần class riêng. Còn `BangCong` là class vì nó có hành vi (tính tổng giờ, đi muộn...) chứ không chỉ chứa dữ liệu. Nếu bài lớn hơn mình sẽ cân nhắc `dataclass` để có kiểm tra kiểu và gợi ý của IDE.

## Câu 3. Nếu lỡ commit và push một file `.env` chứa mật khẩu lên GitHub, bạn phải làm gì?

Trả lời:

1. **Đổi ngay** (thu hồi) mọi mật khẩu, API key, token có trong file. Đây là bước quan trọng nhất, vì phải coi như bí mật đã bị lộ: bot quét GitHub chỉ trong vài phút, và lịch sử commit cùng các bản fork/clone vẫn còn giữ file.
2. Xóa file khỏi repo (`git rm --cached .env`), thêm `.env` vào `.gitignore`, rồi commit.
3. Xóa file khỏi **toàn bộ lịch sử** bằng `git filter-repo` hoặc BFG, rồi `git push --force`. Báo cho người cùng làm để họ clone lại.
4. Kiểm tra log truy cập của dịch vụ xem có bị dùng trái phép không. Lần sau dùng file `.env.example` (không chứa giá trị thật) và bật secret scanning.

## Câu 4. Khi nào một hàm nên trả về giá trị rỗng (0, `[]`, `None`), khi nào nên `raise` lỗi? Lấy ví dụ từ chính bài này.

Trả lời:

- **Trả về rỗng** khi "không có dữ liệu" là một kết quả **bình thường, hợp lệ**, và người gọi không cần xử lý gì đặc biệt. Ví dụ: `bang.tong_gio("NV99")` trả `0`, `theo_thang` trả `{}`, `di_muon` trả `[]`, `tim(bang, "xyz")` trả `[]`. Nhân viên chưa có công thì đúng là có 0 giờ, không phải lỗi, và người gọi vẫn cộng hoặc lặp được bình thường mà không cần `try`.
- **Raise lỗi** khi đầu vào **sai** hoặc hàm **không thể làm đúng việc của nó**, vì im lặng trả rỗng sẽ che giấu lỗi. Ví dụ: `doc_cham_cong("khong_co.csv")` để `FileNotFoundError` bay ra, vì nếu trả `[]` thì người dùng tưởng file rỗng. Khi parse, giờ `25:00` thì `strptime` raise `ValueError` và mình bắt lại để ghi số dòng lỗi. Gọi `di_muon(..., gio_chuan="abc")` cũng nên raise `ValueError`.
- Lỗi được bắt ở tầng giao diện: `bao_cao.py` kiểm tra tham số và file, rồi in thông báo dễ hiểu thay vì để hiện traceback.
