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

# ---------- TaiKhoan ----------
def test_rut_tien_giam_so_du_va_ghi_lich_su():
    tk = TaiKhoan("An", 1000)
    tk.nap(500)
    tk.rut(200)
    assert tk.so_du == 1300
    assert tk.lich_su == [("nap", 500), ("rut", 200)]


def test_rut_qua_so_du_bao_loi():
    tk = TaiKhoan("An", 100)
    with pytest.raises(ValueError, match="Số dư không đủ"):
        tk.rut(500)
    assert tk.so_du == 100          # số dư không bị thay đổi
    assert tk.lich_su == []         # không ghi giao dịch lỗi


@pytest.mark.parametrize("so_tien", [0, -50])
def test_nap_rut_so_tien_khong_hop_le(so_tien):
    tk = TaiKhoan("An", 100)
    with pytest.raises(ValueError):
        tk.nap(so_tien)
    with pytest.raises(ValueError):
        tk.rut(so_tien)


def test_so_du_chi_doc():
    tk = TaiKhoan("An", 100)
    with pytest.raises(AttributeError):
        tk.so_du = 999


def test_str_tai_khoan():
    tk = TaiKhoan("Nguyễn An", 1_000_000)
    tk.nap(500_000)
    assert str(tk) == "TK Nguyễn An: 1.500.000đ"


# ---------- SinhVien ----------
def test_diem_tb_lam_tron_2_chu_so():
    sv = SinhVien("SV01", "An", {"toan": 6, "van": 7, "anh": 7})
    assert sv.diem_tb() == 6.67


# ---------- LopHoc ----------
@pytest.fixture
def lop():
    lop = LopHoc()
    lop.them(SinhVien("SV01", "An", {"toan": 8, "van": 7}))      # 7.5
    lop.them(SinhVien("SV02", "Bình", {"toan": 9, "van": 8.5}))  # 8.75
    lop.them(SinhVien("SV03", "Chi", {"toan": 6, "van": 7}))     # 6.5
    return lop


def test_them_trung_ma_bao_loi(lop):
    with pytest.raises(ValueError):
        lop.them(SinhVien("SV01", "Trùng", {"toan": 5}))


def test_tim_sinh_vien(lop):
    assert lop.tim("SV02").ho_ten == "Bình"
    assert lop.tim("SV99") is None


def test_xep_hang_giam_dan(lop):
    assert [sv.ma for sv in lop.xep_hang()] == ["SV02", "SV01", "SV03"]


def test_diem_tb_lop(lop):
    # (7.5 + 8.75 + 6.5) / 3 = 7.5833... -> 7.58
    assert lop.diem_tb_lop() == 7.58