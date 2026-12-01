# Kiểm tra tuần 1 – Đề B: Bảng chấm công

- Thời gian: 150 phút, tính từ lúc Claude gửi đề (11:10 ngày 01/12/2026). Hạn commit cuối: 13:40.
- Không dùng AI (kể cả hỏi giải thích). Chỉ xem docs.python.org, docs.pytest.org và code của chính bạn Ngày 1–6.
- Commit + push ít nhất 3 lần trong lúc làm (khoảng 30 phút một lần), trên branch `kiem-tra-tuan-1b`.
- Hết giờ thì dừng. Phần chưa xong ghi vào nhat_ky.md. Bài làm thật được ít điểm vẫn hơn bài không phải của mình.

## Dữ liệu

Tự tạo `cham_cong.csv` với các cột:

```text
ngay,ma_nv,ho_ten,gio_vao,gio_ra
2026-11-03,NV01,Nguyễn Văn An,07:55,17:05
```

- Ít nhất 20 dòng, ít nhất 3 nhân viên, trong 2 tháng.
- `ngay` dạng `YYYY-MM-DD`, giờ dạng `HH:MM`.
- Cài sẵn 3 dòng lỗi: một dòng thiếu cột, một dòng giờ sai định dạng (ví dụ `25:00` hoặc `8h`), một dòng giờ ra trước giờ vào.

## Phần A – Code (75 điểm)

Code đặt trong `ngay07/de_B/`.

1. **(15đ)** `doc_cham_cong(duong_dan) -> tuple[list[dict], list[int]]`
   - Trả về list bản ghi hợp lệ và list số dòng lỗi (dòng tiêu đề là dòng 1).
   - Mỗi bản ghi hợp lệ: `ngay` là `datetime.date`, `gio_vao` và `gio_ra` là `datetime.time`, thêm `so_gio` là số giờ làm (float, làm tròn 2 chữ số). Ví dụ 07:55 → 17:05 là 9.17 giờ.
2. **(15đ)** class `BangCong`
   - `them(ban_ghi)`
   - `tong_gio(ma_nv)`: tổng số giờ của một nhân viên (làm tròn 2 chữ số).
   - `so_ngay_lam(ma_nv)`
   - `theo_thang(ma_nv)`: trả về `{"2026-11": tổng giờ, "2026-12": tổng giờ}`.
   - `di_muon(ma_nv, gio_chuan="08:00")`: list các ngày nhân viên vào **sau** giờ chuẩn.
   - Mã nhân viên không có trong bảng thì trả về 0, `{}` hoặc `[]`, không crash.
3. **(15đ)**
   - `top_cham_chi(bang, k=3)`: k nhân viên có tổng giờ cao nhất, dạng `[(ma_nv, ho_ten, tong_gio), ...]`; bằng giờ thì xếp theo `ma_nv`.
   - `tim(bang, tu_khoa)`: tìm trong `ho_ten`, không phân biệt hoa thường, trả về list mã nhân viên **không trùng lặp**.
4. **(15đ)** `bao_cao.py`: chạy `python bao_cao.py cham_cong.csv`
   - In bảng: mỗi nhân viên một dòng gồm mã, tên, số ngày làm, tổng giờ, số lần đi muộn. Có dòng báo các số dòng lỗi.
   - Ghi `bao_cao.json` (tiếng Việt đọc được).
   - Thiếu tham số hoặc file không tồn tại thì in thông báo rõ ràng, không hiện traceback.
5. **(15đ)** Ít nhất 8 test pytest bao phủ cả 4 phần trên, chạy xanh.

## Phần B – Lý thuyết (20 điểm)

Trả lời trong `tra_loi.md`.

## Phần C – Git (5 điểm)

Branch `kiem-tra-tuan-1b`, ít nhất 3 commit trong giờ thi, merge vào `main` bằng Pull Request.
