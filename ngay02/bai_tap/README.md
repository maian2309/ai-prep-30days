# Ngày 2 · Điều kiện, vòng lặp

**Mục tiêu:** viết rẽ nhánh và vòng lặp đúng, tự nhận ra trường hợp biên.
**Bài giảng:** CS50P Lecture 1 (Conditionals) + Lecture 2 (Loops), code mẫu trong `../ly_thuyet/`.

## Bài tập (60 điểm)

Bài 1–4 trong `dieu_kien.py`:

1. **`xep_loai(diem: float) -> str` (15đ):** ≥9 `"Xuất sắc"`, ≥8 `"Giỏi"`, ≥6.5 `"Khá"`, ≥5 `"Trung bình"`, <5 `"Yếu"`; ngoài [0, 10] → `"Không hợp lệ"`.
2. **`la_nam_nhuan(nam: int) -> bool` (10đ):** chia hết cho 4 và không chia hết cho 100, hoặc chia hết cho 400.
3. **`fizzbuzz(n: int) -> list[str]` (10đ):** từ 1 đến n; bội 3 → `"Fizz"`, bội 5 → `"Buzz"`, cả hai → `"FizzBuzz"`, còn lại là số dạng chuỗi.
4. **`tam_giac(n: int) -> str` (10đ):** tam giác căn phải cao n bằng `#`, nối bằng `"\n"`, không có `"\n"` cuối. `tam_giac(3) == "  #\n ##\n###"`.
5. **`doan_so.py` (15đ):** đoán số 1–100, báo "Lớn hơn"/"Nhỏ hơn", tối đa 7 lượt, in số lần đoán. Nhập chữ thì nhắc lại, không crash, không tính lượt.

## Câu hỏi kiểm tra (25 điểm)

1. `for` và `while`: khi nào dùng cái nào? Mỗi loại một ví dụ.
2. `break` và `continue` khác nhau thế nào?
3. `range(1, 10, 3)` sinh ra những số nào? `range(10, 0, -2)` thì sao?
4. Kể ít nhất 4 giá trị được coi là False trong `if`.
5. Vì sao thứ tự các `elif` trong `xep_loai` quan trọng? Đảo thứ tự thì sai ở đâu?

---

**Cách chạy:** kích hoạt venv ở thư mục gốc (`source .venv/Scripts/activate`), `cd` vào thư mục này rồi chạy `python <ten_file>.py`.

**Nộp bài:** `tra_loi.md` (câu hỏi kiểm tra) và `nhat_ky.md` (nhật ký học) nằm cùng thư mục.
