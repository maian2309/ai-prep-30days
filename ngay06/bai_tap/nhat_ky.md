# Nhật ký Ngày 6

- Khởi động (5 câu Ngày 5, không nhìn bài): đúng 5/5 câu. Câu quên: ___
- Thời gian học thực tế: 4 giờ
- 3 điều học được:
  1. Class là bản thiết kế, object là thực thể cụ thể tạo từ class; `__init__` khởi tạo dữ liệu, `self` là object đang gọi method.
  2. Dùng `@property` (không có setter) để làm thuộc tính chỉ đọc, buộc mọi thay đổi số dư phải đi qua `nap()`/`rut()` có kiểm tra điều kiện; dùng `raise ValueError` để báo dữ liệu không hợp lệ.
  3. Viết test với pytest: `assert` để kiểm tra kết quả, `pytest.raises` để kiểm tra code có báo lỗi đúng không, `@pytest.fixture` để tạo dữ liệu dùng chung cho nhiều test.
- 1 điều còn chưa chắc: Khi nào nên dùng `@property` có setter (để kiểm tra giá trị khi gán) thay vì để thuộc tính chỉ đọc; và cách xử lý khi merge branch bị conflict.
- Kết quả chạy `pytest` (dòng cuối): `12 passed`

## Bài 4: Git branch (10đ)

- Link Pull Request (đã merge): https://github.com/maian2309/ai-prep-30days/pull/1
- Learn Git Branching: đã qua 4 màn Introduction Sequence + 4 màn Ramping Up (đính kèm ảnh chụp vào thư mục này, đặt tên `learn_git_branching.png`)
