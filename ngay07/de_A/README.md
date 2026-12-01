# Ngày 7 · Kiểm tra tuần 1 – Đề A: Xử lý sổ thu chi

> Đề A được giữ làm **bài luyện tập**, không tính điểm. Bài thi chính thức là [Đề B](../de_B/).

**Luật thi:** 150 phút, không dùng AI, chỉ xem docs.python.org và docs.pytest.org.

**Dữ liệu:** `giao_dich.csv` (`ngay,mo_ta,so_tien,loai`), ≥ 20 dòng trong 2 tháng, có 3 dòng lỗi (thiếu cột, số tiền âm, ngày sai định dạng).

## Phần A – Code (75 điểm)

1. **(15đ)** `doc_giao_dich(duong_dan) -> tuple[list[dict], list[int]]`: giao dịch hợp lệ (`so_tien` là `int`, `ngay` là `date`) và số dòng lỗi.
2. **(15đ)** class `SoThuChi`: `them`, `tong_thu`, `tong_chi`, `so_du`, `theo_thang`.
3. **(15đ)** `top_chi_tieu(so, k=3)`; `tim(so, tu_khoa)` không phân biệt hoa thường.
4. **(15đ)** `bao_cao.py`: `python bao_cao.py giao_dich.csv` in báo cáo và ghi `bao_cao.json`; thiếu tham số hay không có file thì báo rõ, không traceback.
5. **(15đ)** ≥ 8 test pytest.

## Phần B – Lý thuyết (20 điểm)

1. Mutable/immutable và lỗi `def them(x, ds=[])`.
2. Khi nào dùng dict, khi nào viết class?
3. Quy trình branch → commit → PR → review → merge.
4. Nên bắt exception ở `doc_giao_dich` hay `bao_cao.py`?

## Phần C – Git (5 điểm)

Branch `kiem-tra-tuan-1`, merge bằng PR.

---

**Cách chạy:** kích hoạt venv ở thư mục gốc (`source .venv/Scripts/activate`), `cd` vào thư mục này rồi chạy `python <ten_file>.py` hoặc `pytest`.

**Nộp bài:** `tra_loi.md` (câu hỏi kiểm tra) và `nhat_ky.md` (nhật ký học) nằm cùng thư mục.
