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
        if so_du < 0:
            raise ValueError("Số dư ban đầu không được âm")
        self.chu_tk = chu_tk
        self._so_du = so_du          # thuộc tính "ẩn", chỉ đọc qua property
        self._lich_su = []

    # Viết thuộc tính so_du (@property), các method nap, rut, __str__ ở đây
    @property
    def so_du(self):
        # Không có setter -> tk.so_du = 999 sẽ báo AttributeError
        return self._so_du

    @property
    def lich_su(self):
        # Trả về bản sao để bên ngoài không sửa trực tiếp được lịch sử
        return list(self._lich_su)

    def nap(self, so_tien):
        if so_tien <= 0:
            raise ValueError("Số tiền phải lớn hơn 0")
        self._so_du += so_tien
        self._lich_su.append(("nap", so_tien))

    def rut(self, so_tien):
        if so_tien <= 0:
            raise ValueError("Số tiền phải lớn hơn 0")
        if so_tien > self._so_du:
            raise ValueError("Số dư không đủ")
        self._so_du -= so_tien
        self._lich_su.append(("rut", so_tien))

    def __str__(self):
        so_du_str = f"{self._so_du:,}".replace(",", ".")   # 1,500,000 -> 1.500.000
        return f"TK {self.chu_tk}: {so_du_str}đ"


def main():
    # Tự thử, ví dụ:
    # tk = TaiKhoan("Nguyễn An", 1_000_000)
    # tk.nap(500_000)
    # print(tk)            # TK Nguyễn An: 1.500.000đ
    # print(tk.lich_su)
    tk = TaiKhoan("Nguyễn An", 1_000_000)
    tk.nap(500_000)
    print(tk)              # TK Nguyễn An: 1.500.000đ
    tk.rut(200_000)
    print(tk.lich_su)      # [('nap', 500000), ('rut', 200000)]

    try:
        tk.so_du = 999
    except AttributeError as e:
        print("AttributeError:", e)

    try:
        tk.rut(10_000_000)
    except ValueError as e:
        print("ValueError:", e)   # Số dư không đủ


if __name__ == "__main__":
    main()
