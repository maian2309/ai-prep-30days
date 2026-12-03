"""Test tự kiểm tra. Chạy: pytest"""

import numpy as np

from np_utils import chuan_hoa_z, diem_trong_so


def test_diem_trong_so_vi_du_de():
    diem = np.array([[8, 6], [10, 7]])
    assert np.allclose(diem_trong_so(diem, np.array([0.5, 0.5])), [7.0, 8.5])


def test_chuan_hoa_z_vi_du_de():
    ket_qua = chuan_hoa_z(np.array([[1, 5], [3, 5]]))
    assert np.allclose(ket_qua, [[-1.0, 0.0], [1.0, 0.0]])


def test_diem_trong_so_tong_khac_1():
    diem = np.array([[8, 6], [10, 7]])
    try:
        diem_trong_so(diem, np.array([0.5, 0.6]))
    except ValueError as e:
        assert str(e) == "Tổng trọng số khác 1"
    else:
        assert False, "Expected ValueError for weights not summing to 1"
