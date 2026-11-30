# Kiểm tra tuần 1 – Phần B: Lý thuyết (20 điểm, 5 điểm/câu)

## Câu 1. Giải thích mutable/immutable và lỗi hay gặp khi dùng list làm giá trị mặc định: `def them(x, ds=[])`.

Trả lời:

**Mutable / immutable**

- **Immutable** (bất biến): tạo xong thì không sửa được nội dung, mọi phép "sửa" đều tạo object mới. Ví dụ: `int`, `str`, `tuple`, `datetime.date`.
- **Mutable** (khả biến): sửa được ngay trên object đó. Ví dụ: `list`, `dict`, `set`, object của class tự viết.

Hệ quả quan trọng: gán `b = a` không sao chép dữ liệu, chỉ thêm một cái tên trỏ vào cùng object. Nếu object là mutable thì sửa qua `b` cũng làm `a` thay đổi.

```python
a = [1, 2]
b = a
b.append(3)
print(a)   # [1, 2, 3]
```

**Lỗi với `def them(x, ds=[])`**

Giá trị mặc định chỉ được tạo **một lần, lúc Python chạy dòng `def`**, chứ không tạo mới mỗi lần gọi hàm. Vì vậy mọi lần gọi không truyền `ds` đều dùng chung một list, và dữ liệu dồn lại qua các lần gọi:

```python
def them(x, ds=[]):
    ds.append(x)
    return ds

them(1)   # [1]
them(2)   # [1, 2]  <- mong đợi [2]
```

**Cách sửa trong bài thi:** `SoThuChi.__init__` dùng đúng mẫu `None` thay vì `[]`:

```python
def __init__(self, ds_giao_dich=None):
    self.giao_dich = []              # list mới cho mỗi sổ
    for gd in ds_giao_dich or []:
        self.them(gd)
```

Nếu viết `def __init__(self, ds_giao_dich=[])` rồi gán `self.giao_dich = ds_giao_dich` thì mọi `SoThuChi()` rỗng sẽ dùng chung một list. Thêm giao dịch vào sổ này thì sổ kia cũng có. Test `test_so_rong` có thể sai, tùy thứ tự chạy test.

**Lưu ý thêm trong bài:** mỗi giao dịch là một dict (mutable). `SoThuChi.them` và `top_chi_tieu` không sao chép dict mà giữ chính object đó. Vì vậy nếu nơi gọi sửa `top_chi_tieu(so)[0]["so_tien"] = 0` thì dữ liệu trong sổ cũng đổi theo. Muốn an toàn thì trả về bản sao (`dict(gd)`) hoặc dùng kiểu immutable như `dataclass(frozen=True)`.


## Câu 2. Khi nào nên dùng dict, khi nào nên viết class? Lấy ví dụ từ bài thi.

Trả lời:

**Dùng dict khi:**
- Dữ liệu chỉ để chứa, không có hành vi đi kèm.
- Key sinh ra động từ dữ liệu, chưa biết trước.
- Cần chuyển qua lại với JSON/CSV.

**Viết class khi:**
- Có **trạng thái kèm hành vi**: dữ liệu và các hàm thao tác trên dữ liệu đó đi cùng nhau.
- Cần giữ ràng buộc (invariant), tức chỉ cho phép đưa dữ liệu hợp lệ vào.
- Có nhiều thao tác liên quan, gom vào một chỗ cho dễ dùng và dễ test.

**Ví dụ trong bài thi:**

| Thành phần | Dùng gì | Lý do |
|---|---|---|
| Mỗi giao dịch `{"ngay", "mo_ta", "so_tien", "loai"}` | dict | Chỉ là bản ghi dữ liệu đọc từ một dòng CSV, không có hành vi riêng. `csv.DictReader` trả về dict sẵn. |
| `SoThuChi` | class | Giữ danh sách `giao_dich` (trạng thái), có `them()` kiểm tra loại và số tiền trước khi thêm (ràng buộc), và các phép tính `tong_thu`, `tong_chi`, `so_du`, `theo_thang` dùng chung dữ liệu đó. |
| Kết quả `theo_thang()` `{"2026-10": {"thu": ..., "chi": ...}}` | dict | Key là các tháng, sinh ra từ dữ liệu nên không biết trước. |
| Báo cáo trong `tao_bao_cao()` | dict | Dùng để in ra và `json.dump` thẳng ra `bao_cao.json`. |

**Điểm có thể cải thiện:** việc kiểm tra "loại phải là thu/chi, số tiền > 0" đang bị viết **hai lần**, trong `_chuyen_dong` và trong `SoThuChi.them`. Dict cũng không ngăn được gõ sai key (`gd["sotien"]` chỉ báo lỗi khi chạy). Nếu bài lớn hơn, nên tạo class `GiaoDich` (ví dụ `@dataclass(frozen=True)`) và kiểm tra hợp lệ một lần trong `__post_init__`. Đổi lại thì phải tự viết bước chuyển sang dict khi ghi JSON. Với quy mô bài thi, dùng dict cho giao dịch là chấp nhận được.


## Câu 3. Mô tả quy trình làm một tính năng: tạo branch → commit → Pull Request → review → merge.

Trả lời:

Ví dụ: làm tính năng "Phần 4 – bao_cao.py in báo cáo và ghi JSON".

1. **Tạo branch từ `main` mới nhất.** Không code thẳng trên `main`.
   ```bash
   git checkout main
   git pull
   git checkout -b feature/bao-cao-json
   ```

2. **Code, chạy test, rồi commit từng bước nhỏ.**
   ```bash
   pytest                                   # 15 test phải pass
   git status
   git add bao_cao.py test_so_thu_chi.py
   git commit -m "Them bao_cao.py: in bao cao va ghi bao_cao.json"
   ```
   - Mỗi commit làm một việc, message nói rõ đã làm gì.
   - Không commit file sinh ra tự động. Trong thư mục bài có `__pycache__/` và `.pytest_cache/`, nên thêm chúng (và có thể cả `bao_cao.json` vì đây là file output) vào `.gitignore`.

3. **Push và tạo Pull Request vào `main`.**
   ```bash
   git push -u origin feature/bao-cao-json
   ```
   Mô tả PR gồm: tính năng làm gì, cách chạy (`python bao_cao.py giao_dich.csv`), cách kiểm tra (`pytest`), và output mẫu.

4. **Review.** Người review đọc code và góp ý, ví dụ: "nên bắt `UnicodeDecodeError`", "tách `tao_bao_cao` khỏi `in_bao_cao` để test được". CI chạy `pytest` tự động. Người làm sửa bằng commit mới trên cùng branch rồi push, PR tự cập nhật. Lặp lại tới khi được approve.

5. **Merge.** Khi đã được approve và test xanh thì merge vào `main`. Nếu bị conflict: pull `main` về branch, xử lý conflict, chạy lại `pytest`, rồi push.

6. **Dọn dẹp.**
   ```bash
   git checkout main
   git pull
   git branch -d feature/bao-cao-json
   ```


## Câu 4. Nên bắt exception ở đâu: trong `doc_giao_dich` hay trong `bao_cao.py`? Vì sao?

Trả lời:

Câu trả lời: **cả hai, nhưng mỗi nơi bắt loại lỗi khác nhau.** Nguyên tắc là bắt exception ở nơi **biết cách xử lý** lỗi đó.

**1. Lỗi từng dòng dữ liệu (`ValueError`) → bắt trong `doc_giao_dich`.**

Đề yêu cầu bỏ qua dòng lỗi và báo lại số dòng. Chỉ `doc_giao_dich` biết đang ở dòng nào (`reader.line_num`), nên nó là nơi xử lý được lỗi này:

```python
for dong in reader:
    try:
        hop_le.append(_chuyen_dong(dong))
    except ValueError:
        dong_loi.append(reader.line_num)
```

Lỗi không bị "nuốt" im lặng: số dòng lỗi được **trả về** cho nơi gọi (`return hop_le, dong_loi`), sau đó `bao_cao.py` in ra ("Dòng bị bỏ qua: 11, 14, 20") và ghi vào JSON. Khối `try` chỉ bọc đúng một dòng `_chuyen_dong(dong)` và chỉ bắt `ValueError`, không dùng `except:` trần.

**2. Lỗi cả file (`FileNotFoundError`, `UnicodeDecodeError`) → để bay ra, bắt trong `bao_cao.py`.**

`doc_giao_dich` là hàm thư viện, dùng lại được ở nhiều nơi. Nó không biết khi không có file thì nên in thông báo, thoát chương trình, hay hiện hộp thoại. Nếu nó tự bắt rồi `return [], []` thì báo cáo vẫn in ra "số dư 0đ", tức là **kết quả sai mà không ai biết**. Vì vậy nó để lỗi đi lên (test `test_doc_file_khong_ton_tai` kiểm tra đúng điều này). `main()` trong `bao_cao.py` là tầng giao tiếp với người dùng, nên bắt lỗi ở đây, in thông báo dễ hiểu và trả mã thoát 1:

```python
try:
    ds, dong_loi = doc_giao_dich(duong_dan)
except FileNotFoundError:
    print(f"Không tìm thấy file: {duong_dan}")
    return 1
except UnicodeDecodeError:
    print(f"File {duong_dan} không phải văn bản UTF-8, không đọc được.")
    return 1
```

**Chi tiết đáng chú ý:** `UnicodeDecodeError` là lớp con của `ValueError`. Trong `doc_giao_dich`, lỗi giải mã xảy ra ở dòng `for dong in reader` (lúc đọc file), **nằm ngoài** khối `try`, nên nó bay ra đúng như mong muốn. Nếu đặt `try` bao cả vòng `for` thì `except ValueError` sẽ bắt nhầm lỗi encoding và coi cả file là "dòng lỗi". Đây là lý do nên để khối `try` càng hẹp càng tốt.

**Tóm lại:**
- Lỗi mà hàm biết xử lý và xử lý theo đúng yêu cầu (bỏ dòng sai, ghi lại số dòng) thì bắt trong `doc_giao_dich`.
- Lỗi mà hàm không biết nên xử lý thế nào (file không có, sai encoding) thì để đi lên. `bao_cao.py` bắt, báo cho người dùng và trả mã thoát.
