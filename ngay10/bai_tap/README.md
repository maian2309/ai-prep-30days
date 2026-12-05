# Ngày 10 · Pandas 2: làm sạch, groupby, biểu đồ

**Mục tiêu:** làm sạch dữ liệu có lý do, tổng hợp theo nhóm, vẽ biểu đồ để rút ra nhận định có số liệu.
**Tài liệu:**
- [Kaggle Learn – Pandas](https://www.kaggle.com/learn/pandas) bài 4–6 (Grouping and Sorting; Data Types and Missing Values; Renaming and Combining)
- [Kaggle Learn – Data Visualization](https://www.kaggle.com/learn/data-visualization) bài 1–3 (seaborn: line, bar, heatmap, scatter)

Gõ lại ví dụ vào `../ly_thuyet/`, exercise làm trên Kaggle (giống Ngày 9).

## Lịch học (3 giờ)

| Thời gian | Việc |
| --- | --- |
| 0:00–0:15 | Khởi động: tự trả lời lại 5 câu hỏi Ngày 9, không xem bài cũ |
| 0:15–0:50 | Kaggle Pandas bài 4–6 và exercise |
| 0:50–1:15 | Kaggle Data Visualization bài 1–3 và exercise |
| 1:15–2:45 | Làm 4 bài tập |
| 2:45–3:00 | Nhật ký, commit, nộp bài |

## Dữ liệu

`../dataset/train.csv` (Titanic, 891 dòng). Xem `../dataset/README.md`.

## Bài tập (60 điểm)

Hàm trong `xu_ly.py`, phân tích trong `ngay10.ipynb`.

1. **`lam_sach(df) -> pd.DataFrame` (20đ):** trả về **bản sao**, không sửa `df` gốc.
   - Điền `Age` bằng trung vị **theo nhóm** (`Pclass`, `Sex`); điền `Embarked` bằng giá trị phổ biến nhất.
   - Bỏ cột `Cabin` nhưng tạo cột `CoCabin` (0/1).
   - Thêm `FamilySize = SibSp + Parch + 1` và `DiMotMinh` (True khi `FamilySize == 1`).
2. **Bảng tổng hợp (15đ):** tỉ lệ sống sót theo `Pclass × Sex` (`pivot_table` hoặc `groupby` + `unstack`), và theo nhóm tuổi dùng `pd.cut`: 0–12, 13–18, 19–40, 41–60, trên 60.
3. **3 biểu đồ (15đ),** đủ tiêu đề và nhãn trục: histogram tuổi tách theo `Survived`; cột tỉ lệ sống theo `Pclass`; heatmap tương quan các cột số.
4. **3 nhận định (10đ):** viết bằng lời, mỗi nhận định có **con số dẫn chứng** từ bảng hoặc biểu đồ.

## Câu hỏi kiểm tra (25 điểm)

1. `groupby` theo kiểu split–apply–combine nghĩa là gì? Mô tả bằng ví dụ tỉ lệ sống theo hạng vé.
2. Vì sao điền `Age` theo nhóm (`Pclass`, `Sex`) tốt hơn điền một trung vị chung?
3. `merge` và `concat` khác nhau thế nào?
4. `NaN`, `None` và `0` khác nhau thế nào trong Pandas? Vì sao không nên điền tuổi thiếu bằng 0?
5. Tương quan không phải nhân quả: tìm một ví dụ trong Titanic và giải thích.

---

**Cách chạy:** kích hoạt venv ở thư mục gốc, mở `ngay10.ipynb`, chọn kernel `.venv`. Test hàm: `pytest`. Trước khi nộp: **Restart → Run All**.

**Nộp bài:** `tra_loi.md` và `nhat_ky.md` nằm cùng thư mục. Tuần 2 vẫn **không dùng AI để viết code** (được dùng để dịch đề, ghi vào nhật ký).
