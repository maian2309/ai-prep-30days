# Ngày 9 · Pandas 1: đọc, chọn, tóm tắt dữ liệu

**Mục tiêu:** đặt câu hỏi cho một bộ dữ liệu thật và trả lời bằng 1–2 dòng Pandas.
**Tài liệu:** [Kaggle Learn – Pandas](https://www.kaggle.com/learn/pandas), bài 1–3 (Creating, Reading and Writing; Indexing, Selecting & Assigning; Summary Functions and Maps). Làm hết phần exercise trên Kaggle, gõ lại ví dụ vào `../ly_thuyet/pandas_co_ban.ipynb`.

## Lịch học (3 giờ)

| Thời gian | Việc |
| --- | --- |
| 0:00–0:15 | Khởi động: tự trả lời lại 5 câu hỏi Ngày 8, không xem bài cũ |
| 0:15–1:15 | Kaggle Pandas bài 1–3 và exercise |
| 1:15–1:25 | Tạo tài khoản Kaggle, tải `train.csv` và `test.csv` từ [Titanic](https://www.kaggle.com/competitions/titanic/data), đặt vào `data/` |
| 1:25–2:45 | Làm 10 câu phân tích trong `ngay09.ipynb` |
| 2:45–3:00 | Nhật ký, commit, nộp bài |

## Bài tập (60 điểm, 6 điểm/câu)

Làm trong `ngay09.ipynb`, đọc dữ liệu bằng `pd.read_csv("data/train.csv")`. Mỗi câu gồm **code + kết quả + một câu nhận xét** bằng lời của bạn. Mình sẽ so kết quả với đáp án trên cùng file `train.csv`.

1. Bộ dữ liệu có bao nhiêu dòng, bao nhiêu cột?
2. Cột nào thiếu dữ liệu, thiếu bao nhiêu ô?
3. Tỉ lệ sống sót chung là bao nhiêu phần trăm?
4. Tỉ lệ sống sót của nam và của nữ?
5. Tuổi trung bình và trung vị? Vì sao hai số này khác nhau?
6. Mỗi hạng vé (`Pclass`) có bao nhiêu hành khách?
7. 5 người trả giá vé cao nhất (in `Name`, `Fare`).
8. Trẻ dưới 10 tuổi có tỉ lệ sống sót bao nhiêu?
9. Tạo cột `Title` tách từ `Name` (Mr, Mrs, Miss, Master…) bằng `.str` hoặc `.map`, đếm số lượng mỗi title.
10. Có bao nhiêu hành khách nữ, hạng 1, lên tàu ở cảng C (`Embarked == "C"`)?

## Câu hỏi kiểm tra (25 điểm)

1. `loc` và `iloc` khác nhau thế nào? Mỗi loại một ví dụ trên Titanic.
2. `Series` và `DataFrame` khác nhau thế nào?
3. `map` và `apply` khác nhau thế nào?
4. Giải thích từng bước Pandas làm gì khi chạy `df[df["Age"] > 30]`.
5. Vì sao `df["Age"].mean()` vẫn ra số dù cột có ô trống? Điều này có thể gây hiểu lầm thế nào?

---

**Cách chạy:** kích hoạt venv ở thư mục gốc, mở `ngay09.ipynb` trong VS Code, chọn kernel `.venv`. Trước khi nộp: **Restart → Run All**.

**Nộp bài:** `tra_loi.md` và `nhat_ky.md` nằm cùng thư mục. Tuần 2 vẫn **không dùng AI để viết code**.
