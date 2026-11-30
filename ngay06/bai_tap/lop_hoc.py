"""Ngày 6 – Bài 2 (20đ): class SinhVien và LopHoc.

Tự chạy thử: python lop_hoc.py

Yêu cầu:
- SinhVien(ma, ho_ten, diem: dict)   ví dụ diem = {"toan": 8, "van": 7}
    + diem_tb() -> trung bình các môn, làm tròn 2 chữ số
- LopHoc()
    + them(sv)       -> trùng mã thì raise ValueError
    + tim(ma)        -> trả về SinhVien, không có thì trả None
    + xep_hang()     -> list SinhVien, giảm dần theo diem_tb()
    + diem_tb_lop()  -> trung bình diem_tb() của cả lớp, làm tròn 2 chữ số
"""


class SinhVien:
    # Viết code của bạn ở đây
    def __init__(self, ma, ho_ten, diem: dict):
        self.ma = ma
        self.ho_ten = ho_ten
        self.diem = dict(diem)       # sao chép để không dính với dict bên ngoài

    def diem_tb(self):
        if not self.diem:            # chưa có môn nào -> tránh chia cho 0
            return 0.0
        return round(sum(self.diem.values()) / len(self.diem), 2)

    def __repr__(self):
        return f"SinhVien({self.ma!r}, {self.ho_ten!r}, {self.diem_tb()})"


class LopHoc:
    # Viết code của bạn ở đây
    def __init__(self):
        self._ds = {}                # {ma: SinhVien} -> tìm theo mã rất nhanh

    def them(self, sv):
        if sv.ma in self._ds:
            raise ValueError(f"Trùng mã sinh viên: {sv.ma}")
        self._ds[sv.ma] = sv

    def tim(self, ma):
        return self._ds.get(ma)      # không có -> None

    def xep_hang(self):
        return sorted(self._ds.values(), key=lambda sv: sv.diem_tb(), reverse=True)

    def diem_tb_lop(self):
        if not self._ds:             # lớp rỗng -> tránh chia cho 0
            return 0.0
        tong = sum(sv.diem_tb() for sv in self._ds.values())
        return round(tong / len(self._ds), 2)


def main():
    # Tự thử, ví dụ:
    # lop = LopHoc()
    # lop.them(SinhVien("SV01", "Nguyễn An", {"toan": 8, "van": 7}))
    # print([sv.ho_ten for sv in lop.xep_hang()])
    lop = LopHoc()
    lop.them(SinhVien("SV01", "Nguyễn An", {"toan": 8, "van": 7}))
    lop.them(SinhVien("SV02", "Trần Bình", {"toan": 9, "van": 8.5}))
    lop.them(SinhVien("SV03", "Lê Chi", {"toan": 6, "van": 7, "anh": 7}))

    print([sv.ho_ten for sv in lop.xep_hang()])  # ['Trần Bình', 'Nguyễn An', 'Lê Chi']
    print(lop.tim("SV02"))                       # SinhVien('SV02', 'Trần Bình', 8.75)
    print(lop.tim("SV99"))                       # None
    print(lop.diem_tb_lop())                     # 7.64

    try:
        lop.them(SinhVien("SV01", "Trùng mã", {"toan": 5}))
    except ValueError as e:
        print("ValueError:", e)                  # Trùng mã sinh viên: SV01


if __name__ == "__main__":
    main()
