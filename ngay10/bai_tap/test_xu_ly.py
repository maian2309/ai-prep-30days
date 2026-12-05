"""Test tự kiểm tra (không tính điểm). Chạy: pytest"""

import pandas as pd

from xu_ly import lam_sach


def _du_lieu_mau() -> pd.DataFrame:
    return pd.DataFrame({
        "Pclass": [1, 1, 3, 3],
        "Sex": ["male", "male", "female", "female"],
        "Age": [40.0, None, 20.0, None],
        "SibSp": [0, 1, 0, 2],
        "Parch": [0, 0, 0, 1],
        "Cabin": ["C85", None, None, None],
        "Embarked": ["S", "S", None, "C"],
    })


def test_khong_sua_df_goc():
    df = _du_lieu_mau()
    lam_sach(df)
    assert df["Age"].isnull().sum() == 2
    assert "Cabin" in df.columns


def test_dien_tuoi_theo_nhom():
    ket_qua = lam_sach(_du_lieu_mau())
    assert ket_qua["Age"].tolist() == [40.0, 40.0, 20.0, 20.0]
