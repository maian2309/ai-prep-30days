# Nhật ký Ngày 9

- Khởi động (5 câu hỏi Ngày 8): Đúng 5/5 câu
- Thời gian học thực tế: 2 giờ 15 phút
- Kaggle exercise bài 1–3: đã xong cả 3 bài (Creating, Reading and Writing; Indexing, Selecting & Assigning; Summary Functions and Maps) và đã commit trên Kaggle. Bản dịch tiếng Việt lưu trong `ly_thuyet/`.
- Dùng AI: chỉ để dịch đề bài Kaggle (ly_thuyet/). Code tự gõ
- 3 điều học được:
  1. Lọc dữ liệu theo điều kiện: `df["Age"] > 30` chỉ tạo ra một Series True/False, phải đưa vào `df[...]` hoặc `df.loc[...]` mới ra DataFrame (lỗi mình gặp ở câu 8 bài tập 2).
  2. `loc` chọn theo nhãn và lấy cả hai đầu, `iloc` chọn theo vị trí và bỏ phần tử cuối: `loc[0:4]` ra 5 hàng, `iloc[0:4]` ra 4 hàng.
  3. Các hàm như `mean()` tự bỏ qua ô trống, nên phải kiểm tra `isnull().sum()` trước. Ví dụ trên Titanic: tuổi trung bình chỉ tính trên 714/891 người.
- 1 điều còn chưa chắc: Không có
