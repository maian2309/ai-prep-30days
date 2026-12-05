# Nhật ký Ngày 10

- Khởi động (5 câu hỏi Ngày 9, tự trả lời không xem bài cũ): Đúng 5/5 câu
- Thời gian học thực tế: 4 giờ 12 phút
- Kaggle exercise (Pandas 4–6, Data Visualization 1–3): đã làm xong cả 6 bài (Grouping and Sorting, Data Types and Missing Values, Renaming and Combining, Hello Seaborn, Line Charts, Bar Charts and Heatmaps). Câu phải xem hint/solution: Không có
- Dùng AI: chỉ để dịch đề bài Kaggle (ly_thuyet/). Code tự gõ
- 3 điều học được:
  1. `groupby` làm theo kiểu split–apply–combine: tách nhóm → tính trên từng nhóm → gộp kết quả. Với cột 0/1 như `Survived` thì `.mean()` chính là tỉ lệ.
  2. Điền giá trị thiếu phải dùng `fillna` để chỉ điền ô trống. Gán thẳng `transform(median)` vào cột sẽ ghi đè cả dữ liệu thật (lỗi mình mắc trong `lam_sach`: Age chỉ còn 6 giá trị).
  3. Biểu đồ luôn phải có tiêu đề và nhãn trục. Tương quan trên heatmap (ví dụ `Fare` với `Survived` là 0,26) không có nghĩa là nhân quả, vì có biến gây nhiễu như hạng vé.
- 1 điều còn chưa chắc (bắt buộc ghi ít nhất 1): khi nào nên dùng `merge` và khi nào dùng `join`; `transform` khác `agg`/`apply` thế nào khi dùng với `groupby`.