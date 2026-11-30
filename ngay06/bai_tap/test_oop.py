"""Ngày 6 – Bài 3 (10đ): ít nhất 6 test pytest cho TaiKhoan, SinhVien, LopHoc.

Phải có dùng pytest.raises (ví dụ rút quá số dư, thêm trùng mã).
Chạy: pytest   (đứng ở thư mục ngay06/bai_tap)
"""

import pytest

from tai_khoan import TaiKhoan
from lop_hoc import SinhVien, LopHoc


def test_nap_tien_tang_so_du():
    # Ví dụ mẫu
    tk = TaiKhoan("An", 100)
    tk.nap(50)
    assert tk.so_du == 150


# Viết thêm ít nhất 5 test nữa ở đây
