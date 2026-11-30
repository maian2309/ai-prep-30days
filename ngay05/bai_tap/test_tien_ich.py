"""Ngày 5 – Bài 1 (15đ): viết ít nhất 10 test cho tien_ich.py.

Phải có các trường hợp biên: điểm 5.0, -1, 10.5, năm 1900, chuỗi rỗng.
Chạy: pytest   (đứng ở thư mục ngay05)
Mỗi hàm test bắt đầu bằng chữ test_ để pytest tự tìm thấy.
"""

from tien_ich import xep_loai, la_nam_nhuan, dem_tu


def test_xep_loai_xuat_sac():
    # Ví dụ mẫu: một test kiểm tra một ý
    assert xep_loai(9.5) == "Xuất sắc"


# Viết thêm ít nhất 9 test nữa ở đây
