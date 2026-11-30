"""Ngày 5 – Bài 2 (25đ) và Bài 3 (10đ): đọc/ghi CSV và JSON.

Tự chạy thử: python bang_diem.py
Không dùng AI để viết code. Được hỏi AI giải thích khái niệm hoặc thông báo lỗi.
"""

import csv
import json

from tien_ich import xep_loai


def doc_bang_diem(duong_dan: str) -> list[dict]:
    """Bài 2a.

    Đọc file CSV có cột ho_ten,toan,van,anh (mã hóa UTF-8).
    Trả về list các dict, điểm đã đổi sang float:
      [{"ho_ten": "Nguyễn An", "toan": 8.0, "van": 7.5, "anh": 9.0}, ...]
    Dòng lỗi (thiếu điểm, điểm là chữ) thì BỎ QUA và in cảnh báo kèm số dòng,
    ví dụ: "Cảnh báo: bỏ qua dòng 5 (điểm không hợp lệ)".
    """
    # Viết code của bạn ở đây
    pass


def tinh_ket_qua(ds: list[dict]) -> list[dict]:
    """Bài 2b.

    Thêm vào mỗi dict:
      - "diem_tb": trung bình 3 môn, làm tròn 2 chữ số
      - "xep_loai": dùng hàm xep_loai
    Trả về list đã sắp xếp GIẢM DẦN theo diem_tb.
    """
    # Viết code của bạn ở đây
    pass


def ghi_ket_qua(ds: list[dict], duong_dan: str) -> None:
    """Bài 2c.

    Ghi ds ra file CSV (UTF-8) với cột ho_ten,toan,van,anh,diem_tb,xep_loai.
    Gợi ý: csv.DictWriter.
    """
    # Viết code của bạn ở đây
    pass


def luu_json(ds: list[dict], duong_dan: str) -> None:
    """Bài 3a. Ghi ds ra file JSON, tiếng Việt phải đọc được (ensure_ascii=False)."""
    # Viết code của bạn ở đây
    pass


def doc_json(duong_dan: str) -> list[dict]:
    """Bài 3b. Đọc file JSON do luu_json ghi, trả về list dict."""
    # Viết code của bạn ở đây
    pass


def main():
    # Gợi ý luồng chạy:
    # ds = doc_bang_diem("diem.csv")
    # ket_qua = tinh_ket_qua(ds)
    # ghi_ket_qua(ket_qua, "ket_qua.csv")
    # luu_json(ket_qua, "ket_qua.json")
    # print(doc_json("ket_qua.json"))
    pass


if __name__ == "__main__":
    main()
