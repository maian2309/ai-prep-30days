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
    ds = doc_bang_diem(str(file_csv))

    # Dòng lỗi (Trần Bình) bị bỏ qua, chỉ còn 1 dòng đúng
    assert len(ds) == 1
    # Dòng đúng được đọc đủ và điểm đã đổi sang float
    assert ds[0] == {"ho_ten": "Nguyễn An", "toan": 8.0, "van": 7.5, "anh": 9.0}
    assert isinstance(ds[0]["toan"], float)
    # Không còn tên của dòng lỗi trong kết quả
    assert all(hs["ho_ten"] != "Trần Bình" for hs in ds)


# Viết thêm test ở đây (ví dụ: test tinh_ket_qua sắp xếp đúng, test diem_tb làm tròn)


def test_doc_bang_diem_in_canh_bao_dung_so_dong(tmp_path, capsys):
    file_csv = tmp_path / "diem.csv"
    file_csv.write_text(
        "ho_ten,toan,van,anh\n"
        "Nguyễn An,8,7.5,9\n"
        "Trần Bình,abc,7,8\n",
        encoding="utf-8",
    )
    doc_bang_diem(str(file_csv))
    out = capsys.readouterr().out
    # Dòng "Trần Bình" là dòng 3 trong file (dòng 1 là tiêu đề)
    assert "bỏ qua dòng 3" in out


def test_doc_bang_diem_bo_qua_dong_thieu_diem(tmp_path):
    file_csv = tmp_path / "diem.csv"
    file_csv.write_text(
        "ho_ten,toan,van,anh\n"
        "Lê Cường,7,,8\n"
        "Phạm Dung,6,7\n"
        "Vũ Hoa,5,6,7\n",
        encoding="utf-8",
    )
    ds = doc_bang_diem(str(file_csv))
    # Ô trống và dòng thiếu cột đều bị bỏ qua
    assert [hs["ho_ten"] for hs in ds] == ["Vũ Hoa"]


def test_doc_bang_diem_file_toan_dong_dung(tmp_path):
    file_csv = tmp_path / "diem.csv"
    file_csv.write_text(
        "ho_ten,toan,van,anh\n"
        "Nguyễn An,8,7.5,9\n"
        "Trần Bình,6,7,8\n",
        encoding="utf-8",
    )
    ds = doc_bang_diem(str(file_csv))
    assert len(ds) == 2
    assert ds[1]["ho_ten"] == "Trần Bình"


def test_tinh_ket_qua_sap_xep_giam_dan():
    ds = [
        {"ho_ten": "A", "toan": 5.0, "van": 5.0, "anh": 5.0},
        {"ho_ten": "B", "toan": 9.0, "van": 9.0, "anh": 9.0},
        {"ho_ten": "C", "toan": 7.0, "van": 7.0, "anh": 7.0},
    ]
    kq = tinh_ket_qua(ds)
    assert [hs["ho_ten"] for hs in kq] == ["B", "C", "A"]
    diem = [hs["diem_tb"] for hs in kq]
    assert diem == sorted(diem, reverse=True)


def test_tinh_ket_qua_diem_tb_lam_tron_2_chu_so():
    ds = [{"ho_ten": "A", "toan": 10.0, "van": 6.5, "anh": 9.5}]
    kq = tinh_ket_qua(ds)
    # (10 + 6.5 + 9.5) / 3 = 8.6666... -> 8.67
    assert kq[0]["diem_tb"] == 8.67


def test_tinh_ket_qua_co_them_xep_loai():
    ds = [{"ho_ten": "A", "toan": 8.0, "van": 8.0, "anh": 8.0}]
    kq = tinh_ket_qua(ds)
    assert "diem_tb" in kq[0]
    assert "xep_loai" in kq[0]
    assert kq[0]["diem_tb"] == 8.0


def test_tinh_ket_qua_danh_sach_rong():
    assert tinh_ket_qua([]) == []