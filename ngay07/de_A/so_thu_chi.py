"""Ngày 7 – Kiểm tra tuần 1: đọc file giao dịch và quản lý sổ thu chi.

Gồm:
- doc_giao_dich(duong_dan): đọc CSV, tách dòng hợp lệ và dòng lỗi.
- class SoThuChi: lưu giao dịch, tính tổng thu, tổng chi, số dư, thống kê theo tháng.
- top_chi_tieu(so, k) và tim(so, tu_khoa).
"""

import csv
from datetime import datetime

CAC_COT = ["ngay", "mo_ta", "so_tien", "loai"]
CAC_LOAI = {"thu", "chi"}


def _chuyen_dong(dong: dict) -> dict:
    """Kiểm tra một dòng CSV và chuyển sang đúng kiểu dữ liệu.

    Dòng không hợp lệ thì raise ValueError.
    """
    # Thiếu cột: DictReader điền None vào cột không có giá trị
    for cot in CAC_COT:
        if dong.get(cot) is None or dong[cot].strip() == "":
            raise ValueError(f"Thiếu cột {cot}")
    # Thừa cột: DictReader gom phần thừa vào key None
    if None in dong:
        raise ValueError("Thừa cột")

    ngay = datetime.strptime(dong["ngay"].strip(), "%Y-%m-%d").date()
    so_tien = int(dong["so_tien"].strip())
    if so_tien <= 0:
        raise ValueError("Số tiền phải lớn hơn 0")
    loai = dong["loai"].strip().lower()
    if loai not in CAC_LOAI:
        raise ValueError("Loại phải là thu hoặc chi")

    return {"ngay": ngay, "mo_ta": dong["mo_ta"].strip(), "so_tien": so_tien, "loai": loai}


def doc_giao_dich(duong_dan) -> tuple[list[dict], list[int]]:
    """Đọc file CSV giao dịch.

    Trả về (danh sách giao dịch hợp lệ, danh sách số dòng lỗi).
    Số dòng tính theo file: dòng tiêu đề là dòng 1.
    File không tồn tại thì để FileNotFoundError bay ra cho nơi gọi xử lý.
    """
    hop_le = []
    dong_loi = []
    with open(duong_dan, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for dong in reader:
            try:
                hop_le.append(_chuyen_dong(dong))
            except ValueError:
                dong_loi.append(reader.line_num)
    return hop_le, dong_loi


class SoThuChi:
    def __init__(self, ds_giao_dich=None):
        self.giao_dich = []
        for gd in ds_giao_dich or []:
            self.them(gd)

    def them(self, gd: dict):
        if gd["loai"] not in CAC_LOAI:
            raise ValueError("Loại phải là thu hoặc chi")
        if gd["so_tien"] <= 0:
            raise ValueError("Số tiền phải lớn hơn 0")
        self.giao_dich.append(gd)

    def _tong(self, loai):
        return sum(gd["so_tien"] for gd in self.giao_dich if gd["loai"] == loai)

    def tong_thu(self) -> int:
        return self._tong("thu")

    def tong_chi(self) -> int:
        return self._tong("chi")

    def so_du(self) -> int:
        return self.tong_thu() - self.tong_chi()

    def theo_thang(self) -> dict:
        """Trả về {"2026-11": {"thu": ..., "chi": ...}, ...}, xếp theo tháng tăng dần."""
        ket_qua = {}
        for gd in self.giao_dich:
            thang = gd["ngay"].strftime("%Y-%m")
            if thang not in ket_qua:
                ket_qua[thang] = {"thu": 0, "chi": 0}
            ket_qua[thang][gd["loai"]] += gd["so_tien"]
        return dict(sorted(ket_qua.items()))


def top_chi_tieu(so: SoThuChi, k: int = 3) -> list[dict]:
    """Trả về k khoản chi lớn nhất, xếp từ lớn đến nhỏ."""
    cac_khoan_chi = [gd for gd in so.giao_dich if gd["loai"] == "chi"]
    return sorted(cac_khoan_chi, key=lambda gd: gd["so_tien"], reverse=True)[:k]


def tim(so: SoThuChi, tu_khoa: str) -> list[dict]:
    """Tìm giao dịch có mo_ta chứa tu_khoa, không phân biệt hoa thường."""
    tu_khoa = tu_khoa.casefold()
    return [gd for gd in so.giao_dich if tu_khoa in gd["mo_ta"].casefold()]


if __name__ == "__main__":
    ds, loi = doc_giao_dich("giao_dich.csv")
    so = SoThuChi(ds)
    print("Hợp lệ:", len(ds), "| Dòng lỗi:", loi)
    print("Số dư:", so.so_du())
    print(so.theo_thang())
