"""Xử lý dữ liệu chấm công."""
import csv
from datetime import date, datetime, time

COT = ["ngay", "ma_nv", "ho_ten", "gio_vao", "gio_ra"]


def _doc_gio(s: str) -> time:
    return datetime.strptime(s.strip(), "%H:%M").time()


def _so_gio(vao: time, ra: time) -> float:
    phut = (ra.hour * 60 + ra.minute) - (vao.hour * 60 + vao.minute)
    return round(phut / 60, 2)


# ---------------- Phần 1 ----------------
def doc_cham_cong(duong_dan) -> tuple[list[dict], list[int]]:
    """Đọc file CSV. Trả về (bản ghi hợp lệ, số dòng lỗi). Dòng tiêu đề là dòng 1."""
    hop_le, loi = [], []
    with open(duong_dan, encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        next(reader, None)  # bỏ tiêu đề
        for so_dong, dong in enumerate(reader, start=2):
            if not dong or all(not o.strip() for o in dong):
                continue  # dòng trống, bỏ qua
            try:
                if len(dong) != len(COT):
                    raise ValueError("sai số cột")
                ngay_s, ma_nv, ho_ten, vao_s, ra_s = (o.strip() for o in dong)
                if not ma_nv or not ho_ten:
                    raise ValueError("thiếu mã hoặc tên")
                ngay = date.fromisoformat(ngay_s)
                vao, ra = _doc_gio(vao_s), _doc_gio(ra_s)
                if ra <= vao:
                    raise ValueError("giờ ra phải sau giờ vào")
            except ValueError:
                loi.append(so_dong)
                continue
            hop_le.append({
                "ngay": ngay, "ma_nv": ma_nv, "ho_ten": ho_ten,
                "gio_vao": vao, "gio_ra": ra, "so_gio": _so_gio(vao, ra),
            })
    return hop_le, loi


# ---------------- Phần 2 ----------------
class BangCong:
    def __init__(self, ban_ghi=None):
        self._ds: list[dict] = []
        for bg in ban_ghi or []:
            self.them(bg)

    def them(self, ban_ghi: dict) -> None:
        self._ds.append(ban_ghi)

    def _cua(self, ma_nv):
        return [bg for bg in self._ds if bg["ma_nv"] == ma_nv]

    def ds_ma_nv(self) -> list[str]:
        return sorted({bg["ma_nv"] for bg in self._ds})

    def ho_ten(self, ma_nv) -> str:
        ds = self._cua(ma_nv)
        return ds[0]["ho_ten"] if ds else ""

    def tong_gio(self, ma_nv) -> float:
        return round(sum(bg["so_gio"] for bg in self._cua(ma_nv)), 2)

    def so_ngay_lam(self, ma_nv) -> int:
        return len({bg["ngay"] for bg in self._cua(ma_nv)})

    def theo_thang(self, ma_nv) -> dict:
        kq: dict[str, float] = {}
        for bg in self._cua(ma_nv):
            k = bg["ngay"].strftime("%Y-%m")
            kq[k] = kq.get(k, 0) + bg["so_gio"]
        return {k: round(v, 2) for k, v in sorted(kq.items())}

    def di_muon(self, ma_nv, gio_chuan="08:00") -> list[date]:
        chuan = _doc_gio(gio_chuan) if isinstance(gio_chuan, str) else gio_chuan
        return sorted(bg["ngay"] for bg in self._cua(ma_nv) if bg["gio_vao"] > chuan)


# ---------------- Phần 3 ----------------
def top_cham_chi(bang: BangCong, k: int = 3) -> list[tuple]:
    ds = [(ma, bang.ho_ten(ma), bang.tong_gio(ma)) for ma in bang.ds_ma_nv()]
    ds.sort(key=lambda x: (-x[2], x[0]))
    return ds[:max(k, 0)]


def tim(bang: BangCong, tu_khoa: str) -> list[str]:
    tk = (tu_khoa or "").strip().casefold()
    if not tk:
        return []
    return [ma for ma in bang.ds_ma_nv() if tk in bang.ho_ten(ma).casefold()]