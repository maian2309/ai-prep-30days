"""Test cho Ngày 7. Chạy: pytest (trong thư mục ngay07/bai_tap)"""

import json
from datetime import date
from pathlib import Path

import pytest

from bao_cao import dinh_dang_tien, main
from so_thu_chi import SoThuChi, doc_giao_dich, tim, top_chi_tieu

NOI_DUNG_CSV = """ngay,mo_ta,so_tien,loai
2026-10-01,Lương tháng 10,15000000,thu
2026-10-03,Đi chợ,350000,chi
2026-10-20,Cước điện thoại,150000
2026-10-28,Xem phim,-160000,chi
15/11/2026,Mua áo khoác,650000,chi
2026-11-02,Tiền nhà,4000000,chi
2026-11-05,Bán đồ cũ,500000,thu
2026-11-08,ĐI CHỢ cuối tuần,420000,chi
"""


@pytest.fixture
def file_csv(tmp_path):
    duong_dan = tmp_path / "giao_dich.csv"
    duong_dan.write_text(NOI_DUNG_CSV, encoding="utf-8")
    return duong_dan


@pytest.fixture
def so(file_csv):
    ds, _ = doc_giao_dich(file_csv)
    return SoThuChi(ds)


# ---------- Phần 1: doc_giao_dich ----------

def test_doc_tach_dong_hop_le_va_dong_loi(file_csv):
    ds, dong_loi = doc_giao_dich(file_csv)
    assert len(ds) == 5
    # dòng 4: thiếu cột, dòng 5: số tiền âm, dòng 6: ngày sai định dạng
    assert dong_loi == [4, 5, 6]


def test_doc_chuyen_dung_kieu_du_lieu(file_csv):
    ds, _ = doc_giao_dich(file_csv)
    dau_tien = ds[0]
    assert dau_tien["ngay"] == date(2026, 10, 1)
    assert dau_tien["so_tien"] == 15000000
    assert isinstance(dau_tien["so_tien"], int)
    assert dau_tien["loai"] == "thu"


def test_doc_file_khong_ton_tai(tmp_path):
    with pytest.raises(FileNotFoundError):
        doc_giao_dich(tmp_path / "khong_co.csv")


def test_doc_file_that_co_3_dong_loi():
    ds, dong_loi = doc_giao_dich(Path(__file__).parent / "giao_dich.csv")
    assert len(ds) == 20
    assert len(dong_loi) == 3


# ---------- Phần 2: SoThuChi ----------

def test_tong_thu_tong_chi_so_du(so):
    assert so.tong_thu() == 15500000
    assert so.tong_chi() == 350000 + 4000000 + 420000
    assert so.so_du() == 15500000 - 4770000


def test_theo_thang(so):
    assert so.theo_thang() == {
        "2026-10": {"thu": 15000000, "chi": 350000},
        "2026-11": {"thu": 500000, "chi": 4420000},
    }


def test_them_giao_dich_sai_loai_bi_tu_choi():
    so = SoThuChi()
    with pytest.raises(ValueError):
        so.them({"ngay": date(2026, 11, 1), "mo_ta": "x", "so_tien": 100, "loai": "vay"})


def test_so_rong():
    so = SoThuChi()
    assert so.so_du() == 0
    assert so.theo_thang() == {}


# ---------- Phần 3: top_chi_tieu và tim ----------

def test_top_chi_tieu(so):
    top = top_chi_tieu(so, k=2)
    assert [gd["so_tien"] for gd in top] == [4000000, 420000]
    assert all(gd["loai"] == "chi" for gd in top)


def test_top_chi_tieu_k_lon_hon_so_khoan_chi(so):
    assert len(top_chi_tieu(so, k=10)) == 3


def test_tim_khong_phan_biet_hoa_thuong(so):
    ket_qua = tim(so, "đi chợ")
    assert [gd["mo_ta"] for gd in ket_qua] == ["Đi chợ", "ĐI CHỢ cuối tuần"]
    assert tim(so, "không có") == []


# ---------- Phần 4: bao_cao.py ----------

def test_dinh_dang_tien():
    assert dinh_dang_tien(15000000) == "15.000.000đ"


def test_bao_cao_thieu_tham_so(capsys):
    assert main(["bao_cao.py"]) == 1
    assert "Thiếu tham số" in capsys.readouterr().out


def test_bao_cao_file_khong_ton_tai(capsys):
    assert main(["bao_cao.py", "khong_co.csv"]) == 1
    assert "Không tìm thấy file" in capsys.readouterr().out


def test_bao_cao_ghi_json(file_csv, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)  # để bao_cao.json ghi vào thư mục tạm
    assert main(["bao_cao.py", str(file_csv)]) == 0
    bc = json.loads((tmp_path / "bao_cao.json").read_text(encoding="utf-8"))
    assert bc["so_du"] == 15500000 - 4770000
    assert bc["dong_loi"] == [4, 5, 6]
    assert bc["top_chi_tieu"][0]["mo_ta"] == "Tiền nhà"
