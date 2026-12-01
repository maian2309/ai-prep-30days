# Ngày 1 · Cài đặt, biến, kiểu dữ liệu, hàm

**Mục tiêu:** chạy được Python từ VS Code và terminal, hiểu biến, kiểu dữ liệu và hàm, đẩy commit đầu tiên lên GitHub.
**Bài giảng:** CS50P Lecture 0 (Functions, Variables), code mẫu trong `../ly_thuyet/`.

## Bài tập (60 điểm)

1. **`chao.py` (15đ):** hỏi tên bằng `input`, in `Xin chào, <Tên>!`. Bỏ khoảng trắng hai đầu, viết hoa chữ đầu mỗi từ. Nhập `"  nguyễn văn an "` → `Xin chào, Nguyễn Văn An!`. Nhập rỗng → `Xin chào, bạn!`.
2. **`chuyen_doi.py` (20đ):** `c_sang_f(c: float) -> float` và `bmi(can_nang_kg: float, chieu_cao_m: float) -> float`, làm tròn 1 chữ số. `c_sang_f(37) == 98.6`, `bmi(60, 1.7) == 20.8`. Hàm không gọi `input()`; có `main()` để chạy thử.
3. **`hoa_don.py` (25đ):** `chia_hoa_don(tong: int, so_nguoi: int, tip_phan_tram: float) -> int`. Cộng tip, chia đều, làm tròn **lên** bội số 1.000đ. `chia_hoa_don(1_000_000, 3, 10) == 367000`, `chia_hoa_don(500_000, 4, 0) == 125000`.

## Câu hỏi kiểm tra (25 điểm)

1. `print()` và `return` khác nhau thế nào? Cho ví dụ một hàm in ra màn hình nhưng trả về `None`.
2. Vì sao `"5" + "5"` ra `"55"` còn `5 + 5` ra `10`? `input()` luôn trả về kiểu gì?
3. Sau `a = 3; b = a; a = 4` thì `b` bằng bao nhiêu? Giải thích bằng khái niệm "biến là tên gắn với object".
4. Tham số (parameter) và đối số (argument) khác nhau thế nào?
5. `git add`, `git commit`, `git push`, mỗi lệnh làm gì?

---

**Cách chạy:** kích hoạt venv ở thư mục gốc (`source .venv/Scripts/activate`), `cd` vào thư mục này rồi chạy `python <ten_file>.py`.

**Nộp bài:** `tra_loi.md` (câu hỏi kiểm tra) và `nhat_ky.md` (nhật ký học) nằm cùng thư mục.
