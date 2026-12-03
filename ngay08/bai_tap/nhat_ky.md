# Nhật ký Ngày 8

- Khởi động (xem lại lỗi bị trừ điểm ở kiểm tra tuần 1): Đã xem lại và ghi nhớ
- Thời gian học thực tế: 5 tiếng 12 phút
- 3 điều học được:
  1. `axis` là trục bị gộp mất: với ma trận (5, 3), `mean(axis=0)` cho shape (3,) là trung bình từng cột, còn `mean(axis=1)` cho shape (5,) là trung bình từng hàng. Dùng `keepdims=True` để giữ chiều, nhờ vậy `(x - mean) / std` broadcast đúng trong `chuan_hoa_z`.
  2. Broadcasting so sánh shape từ phải sang trái: `(5, 3) + (3,)` chạy được, `(5, 3) + (5,)` báo lỗi. Muốn cộng theo hàng thì đổi vector thành cột bằng `b[:, np.newaxis]`.
  3. Code vector hóa nhanh hơn vòng `for`: tổng bình phương 10 triệu số mất 0,398 s với vòng `for` và 0,044 s với NumPy (nhanh hơn khoảng 9 lần), vì NumPy chạy vòng lặp bằng C trên vùng nhớ liền nhau.
- 1 điều còn chưa chắc: NumPy tràn số `int64` mà không báo lỗi (tổng ~3,3·10²⁰ vượt giới hạn ~9,2·10¹⁸). Mình chưa nắm chắc khi nào nên đổi sang `float64` và chấp nhận sai số, khi nào phải giữ số nguyên chính xác.
