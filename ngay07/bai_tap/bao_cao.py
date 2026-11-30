"""Ngày 7 – Bài 4: in báo cáo thu chi và ghi bao_cao.json.

Cách chạy: python bao_cao.py giao_dich.csv
"""

import json
import sys

from so_thu_chi import SoThuChi, doc_giao_dich, top_chi_tieu


def dinh_dang_tien(so_tien: int) -> str:
    """15000000 -> '15.000.000đ'"""
    return f"{so_tien:,}".replace(",", ".") + "đ"


def tao_bao_cao(so: SoThuChi, dong_loi: list[int]) -> dict:
    """Gom số liệu thành dict để in ra màn hình và ghi JSON."""
    return {
        "so_giao_dich_hop_le": len(so.giao_dich),
        "dong_loi": dong_loi,
        "tong_thu": so.tong_thu(),
        "tong_chi": so.tong_chi(),
        "so_du": so.so_du(),
        "theo_thang": so.theo_thang(),
        "top_chi_tieu": [
            {"ngay": gd["ngay"].isoformat(), "mo_ta": gd["mo_ta"], "so_tien": gd["so_tien"]}
            for gd in top_chi_tieu(so, 3)
        ],
    }


def in_bao_cao(bc: dict):
    print("=" * 44)
    print("BÁO CÁO THU CHI".center(44))
    print("=" * 44)
    print(f"Giao dịch hợp lệ : {bc['so_giao_dich_hop_le']}")
    if bc["dong_loi"]:
        print(f"Dòng bị bỏ qua   : {', '.join(map(str, bc['dong_loi']))}")
    print("-" * 44)
    print(f"Tổng thu : {dinh_dang_tien(bc['tong_thu']):>20}")
    print(f"Tổng chi : {dinh_dang_tien(bc['tong_chi']):>20}")
    print(f"Số dư    : {dinh_dang_tien(bc['so_du']):>20}")
    print("-" * 44)
    print(f"{'Tháng':<9}{'Thu':>17}{'Chi':>18}")
    for thang, so_lieu in bc["theo_thang"].items():
        print(f"{thang:<9}{dinh_dang_tien(so_lieu['thu']):>17}{dinh_dang_tien(so_lieu['chi']):>18}")
    print("-" * 44)
    print("Top 3 khoản chi lớn nhất:")
    for i, gd in enumerate(bc["top_chi_tieu"], 1):
        print(f"  {i}. {gd['ngay']}  {gd['mo_ta']:<20}{dinh_dang_tien(gd['so_tien']):>12}")
    print("=" * 44)


def main(argv: list[str]) -> int:
    """Trả về mã thoát: 0 là thành công, 1 là có lỗi."""
    if len(argv) < 2:
        print("Thiếu tham số. Cách dùng: python bao_cao.py <duong_dan_file.csv>")
        return 1

    duong_dan = argv[1]
    try:
        ds, dong_loi = doc_giao_dich(duong_dan)
    except FileNotFoundError:
        print(f"Không tìm thấy file: {duong_dan}")
        return 1
    except UnicodeDecodeError:
        print(f"File {duong_dan} không phải văn bản UTF-8, không đọc được.")
        return 1

    bc = tao_bao_cao(SoThuChi(ds), dong_loi)
    in_bao_cao(bc)

    with open("bao_cao.json", "w", encoding="utf-8") as f:
        json.dump(bc, f, ensure_ascii=False, indent=2)
    print("Đã ghi bao_cao.json")
    return 0


if __name__ == "__main__":
    # Windows có thể in ra bằng bảng mã cp1252 và lỗi ở chữ có dấu, nên ép về UTF-8
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv))
