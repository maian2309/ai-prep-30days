"""Ngày 5 – Bài 4 (10đ): test cho bang_diem.py bằng fixture tmp_path.

tmp_path là một thư mục tạm pytest tạo sẵn cho mỗi test và tự dọn sau đó.
Phải test cả dòng lỗi lẫn dòng đúng.
Chạy: pytest
"""

from bang_diem import doc_bang_diem, tinh_ket_qua


def test_doc_bang_diem_bo_qua_dong_loi(tmp_path):
    # Bước 1: tạo file CSV giả trong thư mục tạm
    file_csv = tmp_path / "diem.csv"
    file_csv.write_text(
        "ho_ten,toan,van,anh\n"
        "Nguyễn An,8,7.5,9\n"
        "Trần Bình,abc,7,8\n",
        encoding="utf-8",
    )
    # Bước 2: gọi hàm và kiểm tra kết quả
    # Viết các assert của bạn ở đây
    pass


# Viết thêm test ở đây (ví dụ: test tinh_ket_qua sắp xếp đúng, test diem_tb làm tròn)
