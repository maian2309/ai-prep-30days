# Nhật ký Ngày 7 – Kiểm tra tuần 1

- Giờ bắt đầu: 22h15, 30/11/2026 (tự điền)
- Giờ kết thúc: 00:28, 01/12/2026
- Có dùng AI không: Không
- Phần thấy khó nhất: xử lý dòng lỗi trong `doc_giao_dich`: lấy đúng số dòng theo file (`reader.line_num`, dòng tiêu đề là dòng 1), phát hiện thiếu cột và thừa cột với `csv.DictReader`, và quyết định lỗi nào bắt trong `doc_giao_dich`, lỗi nào để `bao_cao.py` bắt.
- Phần làm chưa xong (nếu có): không. Phần A chạy `pytest` pass 15/15 test, `bao_cao.py` chạy ra `bao_cao.json`. Phần B đủ 4 câu.
