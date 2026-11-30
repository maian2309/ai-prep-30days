"""Ngày 5 – Bài 2 (25đ) và Bài 3 (10đ): đọc/ghi CSV và JSON.

Tự chạy thử: python bang_diem.py
Không dùng AI để viết code. Được hỏi AI giải thích khái niệm hoặc thông báo lỗi.
"""

import csv
import json

from tien_ich import xep_loai

MON = ("toan", "van", "anh")


def doc_bang_diem(duong_dan: str) -> list[dict]:
    """Bài 2a.

    Đọc file CSV có cột ho_ten,toan,van,anh (mã hóa UTF-8).
    Trả về list các dict, điểm đã đổi sang float:
      [{"ho_ten": "Nguyễn An", "toan": 8.0, "van": 7.5, "anh": 9.0}, ...]
    Dòng lỗi (thiếu điểm, điểm là chữ) thì BỎ QUA và in cảnh báo kèm số dòng,
    ví dụ: "Cảnh báo: bỏ qua dòng 5 (điểm không hợp lệ)".
    """
    # Viết code của bạn ở đây
    ds = []
    with open(duong_dan, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        # Dòng 1 là tiêu đề nên dữ liệu bắt đầu từ dòng 2
        for so_dong, dong in enumerate(reader, start=2):
            try:
                hs = {"ho_ten": dong["ho_ten"].strip()}
                for mon in MON:
                    hs[mon] = float(dong[mon])  # "" hoặc "tám" -> ValueError
            except (ValueError, TypeError, AttributeError):
                # TypeError/AttributeError: dòng thiếu cột (giá trị là None)
                print(f"Cảnh báo: bỏ qua dòng {so_dong} (điểm không hợp lệ)")
                continue
            ds.append(hs)
    return ds


def tinh_ket_qua(ds: list[dict]) -> list[dict]:
    """Bài 2b.

    Thêm vào mỗi dict:
      - "diem_tb": trung bình 3 môn, làm tròn 2 chữ số
      - "xep_loai": dùng hàm xep_loai
    Trả về list đã sắp xếp GIẢM DẦN theo diem_tb.
    """
    # Viết code của bạn ở đây
    for hs in ds:
        hs["diem_tb"] = round(sum(hs[mon] for mon in MON) / len(MON), 2)
        hs["xep_loai"] = xep_loai(hs["diem_tb"])
    return sorted(ds, key=lambda hs: hs["diem_tb"], reverse=True)


def ghi_ket_qua(ds: list[dict], duong_dan: str) -> None:
    """Bài 2c.

    Ghi ds ra file CSV (UTF-8) với cột ho_ten,toan,van,anh,diem_tb,xep_loai.
    Gợi ý: csv.DictWriter.
    """
    # Viết code của bạn ở đây
    cot = ["ho_ten", "toan", "van", "anh", "diem_tb", "xep_loai"]
    with open(duong_dan, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=cot)
        writer.writeheader()
        writer.writerows(ds)


def luu_json(ds: list[dict], duong_dan: str) -> None:
    """Bài 3a. Ghi ds ra file JSON, tiếng Việt phải đọc được (ensure_ascii=False)."""
    # Viết code của bạn ở đây
    with open(duong_dan, "w", encoding="utf-8") as f:
        json.dump(ds, f, ensure_ascii=False, indent=2)


def doc_json(duong_dan: str) -> list[dict]:
    """Bài 3b. Đọc file JSON do luu_json ghi, trả về list dict."""
    # Viết code của bạn ở đây
    with open(duong_dan, encoding="utf-8") as f:
        return json.load(f)


def main():
    # Gợi ý luồng chạy:
    ds = doc_bang_diem("diem.csv")
    ket_qua = tinh_ket_qua(ds)
    ghi_ket_qua(ket_qua, "ket_qua.csv")
    luu_json(ket_qua, "ket_qua.json")
    print(json.dumps(doc_json("ket_qua.json"), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
