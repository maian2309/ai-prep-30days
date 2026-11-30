# Nhật ký Ngày 5

- Khởi động (5 câu Ngày 4, không nhìn bài): đúng 5/5 câu. Câu quên:
- Thời gian học thực tế: 3 giờ 30 phút
- 3 điều học được:
  1. Đọc/ghi file CSV bằng `csv.DictReader` và `csv.DictWriter` trong khối `with open(..., encoding="utf-8", newline="")`; mỗi dòng đọc ra là một dict theo tên cột. Dòng lỗi (ô trống, điểm là chữ như `tám`, dòng thiếu cột) được bắt bằng `try / except (ValueError, TypeError, AttributeError)` rồi bỏ qua, in cảnh báo kèm số dòng nhờ `enumerate(reader, start=2)` (dòng 1 là tiêu đề).
  2. Xử lý và lưu kết quả: tính `diem_tb` bằng `round(sum(...) / 3, 2)`, xếp loại bằng hàm `xep_loai` import từ `tien_ich`, sắp xếp giảm dần bằng `sorted(ds, key=lambda hs: hs["diem_tb"], reverse=True)`. Lưu ra JSON bằng `json.dump(..., ensure_ascii=False, indent=2)` để tiếng Việt đọc được; in ra terminal giống file JSON bằng `json.dumps(...)` với cùng tham số.
  3. Viết test với `pytest`: mỗi hàm bắt đầu bằng `test_`, mỗi test kiểm tra một ý bằng `assert`; dùng fixture `tmp_path` để tạo file CSV giả trong thư mục tạm (pytest tự dọn), và fixture `capsys` để bắt nội dung `print` ra màn hình, kiểm tra cảnh báo in đúng số dòng. Test cả dòng đúng, dòng lỗi và trường hợp biên (danh sách rỗng, điểm 5.0, -1, 10.5, năm 1900, chuỗi rỗng).
- 1 điều còn chưa chắc: Khi nào nên để hàm đọc file tự bỏ qua dòng lỗi và chỉ in cảnh báo, khi nào nên `raise` lỗi để nơi gọi tự xử lý; và so sánh số thực trong test như `assert diem_tb == 8.67` có lúc nào bị sai do làm tròn không (có nên dùng `pytest.approx`).
- Kết quả chạy `pytest` (dán dòng cuối, ví dụ "15 passed in 0.05s"): 24 passed in 0.04s
