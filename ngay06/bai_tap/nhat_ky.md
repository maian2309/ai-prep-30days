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
- Lịch sử branch (`git log --oneline --graph -8`):

```text
*   5e06ce0 (HEAD -> main, origin/main, origin/HEAD) Merge pull request #2 from maian2309/ngay06-nhat-ky
|\  
| * 7140fab (origin/ngay06-nhat-ky) Ngày 6: cập nhật nhật ký và ảnh Learn Git Branching
|/  
*   c65df57 Merge pull request #1 from maian2309/ngay06
|\  
| * 39f2405 (origin/ngay06) Ngày 6: OOP TaiKhoan, LopHoc và test pytest
|/  
* a99e20a Lý thuyết: thay bằng code bài giảng CS50P (bài 0–6 và 8), đặt thẳng trong ly_thuyet
* 55f1dc2 Ngày 05: Sửa theo nhận xét bản final
* c08060d Ngày 05: Nộp bài tập
* 8bdc280 Sắp xếp lại: Mỗi ngày chia ly_thuyet và bai_tap, venv chung ổ gốc
```

- Các bước mình đã làm để đưa code từ branch `ngay06` vào `main`:
  Mình tạo branch mới bằng `git switch -c ngay06`, viết code và test rồi commit trên branch đó. Sau đó mình đẩy branch lên GitHub bằng `git push -u origin ngay06`. Trên GitHub, mình mở Pull Request từ `ngay06` vào `main`, kiểm tra lại các thay đổi rồi bấm **Merge pull request**. Cuối cùng mình quay về `main` ở máy (`git switch main`) và chạy `git pull` để lấy bản đã merge về.
