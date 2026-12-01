import json
from datetime import date, time

import pytest

import bao_cao
from cham_cong import BangCong, doc_cham_cong, tim, top_cham_chi

CSV_MAU = """ngay,ma_nv,ho_ten,gio_vao,gio_ra
2026-11-03,NV01,Nguyễn Văn An,07:55,17:05
2026-11-03,NV02,Trần Thị Bình,08:10,17:00
2026-11-04,NV01,Nguyễn Văn An,08:05,17:00
2026-11-06,NV01,Nguyễn Văn An,07:50
2026-11-09,NV02,Trần Thị Bình,25:00,17:00
2026-11-09,NV03,Lê Minh Cường,17:00,08:00
2026-12-01,NV01,Nguyễn Văn An,07:52,17:02
2026-12-01,NV03,Lê Minh Cường,08:00,17:00
"""


@pytest.fixture
def file_csv(tmp_path):
    p = tmp_path / "cham_cong.csv"
    p.write_text(CSV_MAU, encoding="utf-8")
    return p


@pytest.fixture
def bang(file_csv):
    ban_ghi, _ = doc_cham_cong(file_csv)
    return BangCong(ban_ghi)


# ---- Phần 1 ----
def test_doc_kieu_du_lieu_va_so_gio(file_csv):
    ban_ghi, _ = doc_cham_cong(file_csv)
    bg = ban_ghi[0]
    assert bg["ngay"] == date(2026, 11, 3)
    assert bg["gio_vao"] == time(7, 55) and bg["gio_ra"] == time(17, 5)
    assert bg["so_gio"] == 9.17


def test_doc_phat_hien_dong_loi(file_csv):
    ban_ghi, loi = doc_cham_cong(file_csv)
    assert loi == [5, 6, 7]  # thiếu giờ ra, giờ 25:00, ra trước vào
    assert len(ban_ghi) == 5


# ---- Phần 2 ----
def test_tong_gio_va_so_ngay(bang):
    assert bang.tong_gio("NV01") == round(9.17 + 8.92 + 9.17, 2)
    assert bang.so_ngay_lam("NV01") == 3


def test_theo_thang(bang):
    assert bang.theo_thang("NV01") == {"2026-11": 18.09, "2026-12": 9.17}


def test_di_muon(bang):
    assert bang.di_muon("NV01") == [date(2026, 11, 4)]
    assert bang.di_muon("NV03") == []  # đúng 08:00 không tính muộn
    assert bang.di_muon("NV01", gio_chuan="07:53") == [date(2026, 11, 3), date(2026, 11, 4)]


def test_ma_khong_ton_tai(bang):
    assert bang.tong_gio("XX") == 0
    assert bang.so_ngay_lam("XX") == 0
    assert bang.theo_thang("XX") == {}
    assert bang.di_muon("XX") == []


# ---- Phần 3 ----
def test_top_cham_chi_va_hoa_bang_gio():
    b = BangCong()
    for ma, ten in [("NV02", "B"), ("NV01", "A"), ("NV03", "C")]:
        b.them({"ngay": date(2026, 11, 3), "ma_nv": ma, "ho_ten": ten,
                "gio_vao": time(8), "gio_ra": time(17), "so_gio": 9.0})
    b.them({"ngay": date(2026, 11, 4), "ma_nv": "NV03", "ho_ten": "C",
            "gio_vao": time(8), "gio_ra": time(9), "so_gio": 1.0})
    assert top_cham_chi(b, 3) == [("NV03", "C", 10.0), ("NV01", "A", 9.0), ("NV02", "B", 9.0)]
    assert len(top_cham_chi(b, 1)) == 1


def test_tim_khong_phan_biet_hoa_thuong(bang):
    assert tim(bang, "NGUYỄN") == ["NV01"]
    assert tim(bang, "thị") == ["NV02"]
    assert tim(bang, "khong co") == []


# ---- Phần 4 ----
def test_bao_cao_ghi_json(file_csv, tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    assert bao_cao.main([str(file_csv)]) == 0
    out = capsys.readouterr().out
    assert "NV01" in out and "Dòng lỗi: 5, 6, 7" in out
    text = (tmp_path / "bao_cao.json").read_text(encoding="utf-8")
    assert "Nguyễn Văn An" in text  # tiếng Việt đọc được, không bị \\uXXXX
    data = json.loads(text)
    assert data["dong_loi"] == [5, 6, 7]


def test_bao_cao_thieu_tham_so_va_file_khong_ton_tai(capsys):
    assert bao_cao.main([]) == 1
    assert "thiếu tham số" in capsys.readouterr().out
    assert bao_cao.main(["khong_co.csv"]) == 1
    out = capsys.readouterr().out
    assert "không tìm thấy" in out and "Traceback" not in out