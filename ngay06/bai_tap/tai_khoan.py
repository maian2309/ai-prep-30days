"""Ngày 6 – Bài 1 (20đ): class TaiKhoan.

Tự chạy thử: python tai_khoan.py
Không dùng AI để viết code. Được hỏi AI giải thích khái niệm hoặc thông báo lỗi.

Yêu cầu:
- TaiKhoan(chu_tk: str, so_du: int = 0)
- nap(so_tien) và rut(so_tien):
    + so_tien <= 0               -> raise ValueError
    + rút quá số dư              -> raise ValueError("Số dư không đủ")
- so_du CHỈ ĐỌC: dùng @property (gán tk.so_du = 999 phải báo lỗi AttributeError)
- lich_su: list các giao dịch dạng (loai, so_tien), ví dụ [("nap", 500000), ("rut", 200000)]
- str(tk) -> "TK Nguyễn An: 1.500.000đ"   (dấu chấm ngăn cách hàng nghìn)
"""


class TaiKhoan:
    def __init__(self, chu_tk: str, so_du: int = 0):
        # Viết code của bạn ở đây
        pass

    # Viết thuộc tính so_du (@property), các method nap, rut, __str__ ở đây


def main():
    # Tự thử, ví dụ:
    # tk = TaiKhoan("Nguyễn An", 1_000_000)
    # tk.nap(500_000)
    # print(tk)            # TK Nguyễn An: 1.500.000đ
    # print(tk.lich_su)
    pass


if __name__ == "__main__":
    main()
