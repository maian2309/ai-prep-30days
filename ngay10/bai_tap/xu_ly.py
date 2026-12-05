"""Ngày 10 – Bài 1 (20 điểm).

Tự chạy thử: python xu_ly.py
Không dùng AI để viết code.
"""

import pandas as pd


def lam_sach(df: pd.DataFrame) -> pd.DataFrame:
    """Làm sạch dữ liệu Titanic, trả về BẢN SAO (không sửa df gốc).

    - Age thiếu  -> trung vị theo nhóm (Pclass, Sex)
    - Embarked thiếu -> giá trị phổ biến nhất
    - Bỏ cột Cabin, thêm CoCabin: 1 nếu có Cabin, 0 nếu không
    - Thêm FamilySize = SibSp + Parch + 1
    - Thêm DiMotMinh: True khi FamilySize == 1
    """
    df = df.copy()
    # Age thiếu  -> trung vị theo nhóm (Pclass, Sex)
    df['Age'] = df['Age'].fillna(df.groupby(['Pclass', 'Sex'])['Age'].transform('median'))
    # Embarked thiếu -> giá trị phổ biến nhất
    df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])
    # Bỏ cột Cabin, thêm CoCabin: 1 nếu có Cabin, 0 nếu không
    df['CoCabin'] = df['Cabin'].notnull().astype(int)
    df = df.drop('Cabin', axis=1)
    # Thêm FamilySize = SibSp + Parch + 1
    df['FamilySize'] = df['SibSp'] + df['Parch'] + 1
    # Thêm DiMotMinh: True khi FamilySize == 1
    df['DiMotMinh'] = df['FamilySize'] == 1

    return df


if __name__ == "__main__":
    du_lieu = pd.read_csv("../dataset/train.csv")
    sach = lam_sach(du_lieu)
    print(sach.head())
    print(sach.isnull().sum())
