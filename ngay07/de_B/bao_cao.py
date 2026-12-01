"""Chạy: python bao_cao.py cham_cong.csv"""
import json
import sys
from pathlib import Path

from cham_cong import BangCong, doc_cham_cong


def tao_bao_cao(bang: BangCong, dong_loi: list[int]) -> dict:
    nhan_vien = []
    for ma in bang.ds_ma_nv():
        nhan_vien.append({
            "ma_nv": ma,
            "ho_ten": bang.ho_ten(ma),
            "so_ngay_lam": bang.so_ngay_lam(ma),
            "tong_gio": bang.tong_gio(ma),
            "so_lan_di_muon": len(bang.di_muon(ma)),
            "theo_thang": bang.theo_thang(ma),
        })
    return {"nhan_vien": nhan_vien, "dong_loi": dong_loi}


def in_bang(bao_cao: dict) -> None:
    print(f"{'Mã':<6}{'Họ tên':<20}{'Số ngày':>8}{'Tổng giờ':>10}{'Đi muộn':>9}")
    print("-" * 53)
    for nv in bao_cao["nhan_vien"]:
        print(f"{nv['ma_nv']:<6}{nv['ho_ten']:<20}{nv['so_ngay_lam']:>8}"
              f"{nv['tong_gio']:>10.2f}{nv['so_lan_di_muon']:>9}")
    loi = bao_cao["dong_loi"]
    print("-" * 53)
    print("Dòng lỗi: " + (", ".join(map(str, loi)) if loi else "không có"))


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        print("Lỗi: thiếu tham số. Cách dùng: python bao_cao.py <file_cham_cong.csv>")
        return 1
    duong_dan = Path(argv[0])
    if not duong_dan.is_file():
        print(f"Lỗi: không tìm thấy file '{duong_dan}'.")
        return 1
    try:
        ban_ghi, dong_loi = doc_cham_cong(duong_dan)
    except (OSError, UnicodeDecodeError) as e:
        print(f"Lỗi: không đọc được file '{duong_dan}': {e}")
        return 1

    bao_cao = tao_bao_cao(BangCong(ban_ghi), dong_loi)
    in_bang(bao_cao)
    with open("bao_cao.json", "w", encoding="utf-8") as f:
        json.dump(bao_cao, f, ensure_ascii=False, indent=2)
    print("Đã ghi bao_cao.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())