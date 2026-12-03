"""Ngày 8 – Bài 1 và Bài 2 (30 điểm).

Tự chạy thử: python np_utils.py
Không dùng AI để viết code. Được hỏi AI giải thích khái niệm hoặc thông báo lỗi.
"""

import numpy as np


def diem_trong_so(diem: np.ndarray, trong_so: np.ndarray) -> np.ndarray:
    """Bài 1 (15đ).

    diem: shape (so_sv, so_mon); trong_so: shape (so_mon,).
    Trả về mảng shape (so_sv,) là điểm trung bình có trọng số của từng sinh viên.
    - Tổng trọng số khác 1 (sai số 1e-9) -> raise ValueError
    - Sai shape -> raise ValueError
    Không dùng vòng for.

    Ví dụ:
        diem = np.array([[8, 6], [10, 7]])
        diem_trong_so(diem, np.array([0.5, 0.5]))  -> array([7. , 8.5])
    """
    # Viết code của bạn ở đây
    if len(diem.shape) != 2 or len(trong_so.shape) != 1:
        raise ValueError("Sai shape")
    if abs(np.sum(trong_so) - 1) > 1e-9:
        raise ValueError("Tổng trọng số khác 1")
    return np.dot(diem, trong_so)
    pass


def chuan_hoa_z(x: np.ndarray, axis: int = 0) -> np.ndarray:
    """Bài 2 (15đ).

    Trả về (x - mean) / std tính theo axis.
    Cột có std == 0 thì trả 0 cho cả cột (không được ra nan).

    Ví dụ:
        chuan_hoa_z(np.array([[1, 5], [3, 5]]))  -> array([[-1., 0.], [ 1., 0.]])
    """
    # Viết code của bạn ở đây
    mean = np.mean(x, axis=axis, keepdims=True)
    std = np.std(x, axis=axis, keepdims=True)
    std[std == 0] = 1  # Tránh chia cho 0
    return (x - mean) / std
    pass


if __name__ == "__main__":
    # Tự thử nhanh ở đây
    print(diem_trong_so(np.array([[8, 6], [10, 7]]), np.array([0.5, 0.5])))
    print(chuan_hoa_z(np.array([[1, 5], [3, 5]])))
    pass
