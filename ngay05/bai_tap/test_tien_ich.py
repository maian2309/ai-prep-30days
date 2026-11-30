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


# ----- xep_loai -----

def test_xep_loai_bien_9():
    assert xep_loai(9.0) == "Xuất sắc"


def test_xep_loai_gioi():
    assert xep_loai(8.0) == "Giỏi"
    assert xep_loai(8.9) == "Giỏi"


def test_xep_loai_kha():
    assert xep_loai(6.5) == "Khá"
    assert xep_loai(7.9) == "Khá"


def test_xep_loai_bien_5():
    # Biên: đúng 5.0 là Trung bình, dưới 5 một chút là Yếu
    assert xep_loai(5.0) == "Trung bình"
    assert xep_loai(4.99) == "Yếu"


def test_xep_loai_bien_0_va_10():
    assert xep_loai(0) == "Yếu"
    assert xep_loai(10) == "Xuất sắc"


def test_xep_loai_am_khong_hop_le():
    assert xep_loai(-1) == "Không hợp lệ"


def test_xep_loai_qua_10_khong_hop_le():
    assert xep_loai(10.5) == "Không hợp lệ"


# ----- la_nam_nhuan -----

def test_nam_chia_het_cho_4_la_nhuan():
    assert la_nam_nhuan(2024) is True


def test_nam_khong_chia_het_cho_4():
    assert la_nam_nhuan(2023) is False


def test_nam_1900_khong_nhuan():
    # Chia hết cho 100 nhưng không chia hết cho 400
    assert la_nam_nhuan(1900) is False


def test_nam_2000_nhuan():
    # Chia hết cho 400
    assert la_nam_nhuan(2000) is True


# ----- dem_tu -----

def test_dem_tu_chuoi_rong():
    assert dem_tu("") == {}


def test_dem_tu_khong_phan_biet_hoa_thuong():
    assert dem_tu("Mèo mèo MÈO") == {"mèo": 3}


def test_dem_tu_bo_dau_cau():
    assert dem_tu("Chào bạn, chào bạn!") == {"chào": 2, "bạn": 2}


def test_dem_tu_nhieu_khoang_trang():
    assert dem_tu("  một   hai  ") == {"một": 1, "hai": 1}
