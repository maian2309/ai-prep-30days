# Nhật ký Ngày 7 – Kiểm tra tuần 1 – Đề B

- Giờ bắt đầu: 11:10, 01/12/2026 (giờ Claude gửi đề)
- Giờ kết thúc: 13:40, 01/12/2026
- Có sử dụng AI hay không: Không
- Phần thấy khó nhất: Đọc và kiểm tra dữ liệu trong `doc_cham_cong` (Phần A, câu 1). File `cham_cong.csv` có 3 dòng lỗi, mỗi dòng một kiểu: dòng 13 thiếu giờ ra, dòng 14 có giờ vào `25:00`, dòng 15 có giờ ra (08:00) trước giờ vào (17:00). Phải bắt được cả ba, ghi đúng số dòng (dòng tiêu đề là dòng 1) và bỏ qua dòng trống cuối file. Thêm nữa, phải quyết định vào đúng 08:00 có tính đi muộn không (mình chọn là không) và ca có giờ ra trước giờ vào thì coi là lỗi chứ không phải ca qua đêm. Viết test cho `bao_cao.py` cũng mất thời gian, vì phải bắt output in ra màn hình và đổi thư mục chạy để kiểm tra file `bao_cao.json`.
- Phần làm chưa xong (nếu có): Không có. Đã xong:
  - `cham_cong.py`: `doc_cham_cong`, class `BangCong` (`them`, `tong_gio`, `so_ngay_lam`, `theo_thang`, `di_muon`), `top_cham_chi`, `tim`.
  - `bao_cao.py`: in bảng theo nhân viên và dòng lỗi (13, 14, 15), ghi `bao_cao.json` giữ nguyên dấu tiếng Việt, báo lỗi rõ ràng khi thiếu tham số hoặc không tìm thấy file.
  - `test_cham_cong.py`: 10 test pytest phủ cả 4 phần, chạy xanh hết (10 passed).
  - `tra_loi_ly_thuyet.md`: trả lời 4 câu lý thuyết của Phần B.
- Ghi chú cho lần sau: Phần lý thuyết cần viết lại bằng lời của mình trước khi nộp.
