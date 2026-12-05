# Trả lời câu hỏi kiểm tra – Ngày 10

## Câu 1. `groupby` theo kiểu split–apply–combine nghĩa là gì? Mô tả bằng ví dụ tỉ lệ sống theo hạng vé.

Trả lời: `groupby` làm 3 bước:

- **Split (tách):** chia bảng thành các nhóm nhỏ theo giá trị của một cột. Với `df_sach.groupby('Pclass')`, bảng được tách thành 3 nhóm: hạng 1 (216 người), hạng 2 (184 người), hạng 3 (491 người).
- **Apply (áp dụng):** chạy một hàm trên từng nhóm. Với `.Survived.mean()`, mỗi nhóm tính trung bình cột `Survived`. Vì `Survived` chỉ có 0 và 1 nên trung bình chính là tỉ lệ sống.
- **Combine (gộp):** ghép kết quả của các nhóm thành một Series, index là `Pclass`: hạng 1 là 0,630, hạng 2 là 0,473, hạng 3 là 0,242.

## Câu 2. Vì sao điền `Age` theo nhóm (`Pclass`, `Sex`) tốt hơn điền một trung vị chung?

Trả lời: Tuổi khác nhau khá nhiều giữa các nhóm. Trung vị chung là 28 tuổi. Nếu tách theo nhóm thì nam hạng 1 là 40 tuổi, nữ hạng 1 là 35, còn nữ hạng 3 chỉ 21,5. Nếu điền 28 cho mọi người, một ông khách hạng 1 bị thiếu tuổi sẽ bị "trẻ hóa" 12 tuổi. Điền theo nhóm dùng thêm thông tin đã biết về người đó (hạng vé, giới tính), nên giá trị điền vào gần với tuổi thật hơn. Cách này cũng ít làm méo sự khác biệt về tuổi giữa các nhóm khi phân tích sau này.

## Câu 3. `merge` và `concat` khác nhau thế nào?

Trả lời:

- **`concat`** dùng để **nối các bảng có cùng cột chồng lên nhau** theo chiều dọc, giống như thêm hàng. Ví dụ: nối bảng rượu Ý và bảng rượu Pháp thành một bảng. Lệnh này không so khớp theo khóa nào cả, chỉ đặt bảng này nối tiếp bảng kia.
- **`merge`** (và `join`) dùng để **ghép theo chiều ngang dựa trên một cột khóa chung**, giống JOIN trong SQL. Ví dụ: ghép bảng giải đấu với bảng vận động viên qua `MeetID`. Những hàng có cùng giá trị khóa sẽ được ghép vào nhau, và bảng mới có thêm cột.

## Câu 4. `NaN`, `None` và `0` khác nhau thế nào trong Pandas? Vì sao không nên điền tuổi thiếu bằng 0?

Trả lời:

- **`NaN`** ("Not a Number") là cách Pandas đánh dấu **ô bị thiếu** trong cột số, có kiểu `float64`. Các hàm như `mean()` và `median()` tự bỏ qua `NaN`.
- **`None`** là giá trị "không có gì" của Python. Trong cột số, Pandas tự đổi `None` thành `NaN`. Trong cột chữ (`object`) thì nó vẫn giữ là `None`. Cả hai đều được `isnull()` coi là thiếu.
- **`0`** là **một con số thật**, không phải ô thiếu. `isnull()` không bắt được nó, và nó được tính vào trung bình.

Không nên điền tuổi thiếu bằng 0 vì làm vậy là bịa ra 177 em bé 0 tuổi. Tuổi trung bình sẽ bị kéo xuống rất mạnh, và nhóm 0–12 tuổi bị phình to sai sự thật. Mọi kết luận về trẻ em, ví dụ "trẻ em được ưu tiên", sẽ bị lệch. Ngoài ra, sau khi điền 0 thì không còn phân biệt được đâu là ô vốn bị thiếu.

## Câu 5. Tương quan không phải nhân quả: tìm một ví dụ trong Titanic và giải thích.

Trả lời: Trong heatmap, `Fare` (giá vé) tương quan dương với `Survived` (0,26). Nhưng điều này **không có nghĩa là trả tiền vé cao hơn thì sẽ sống**. Giá vé cao thường đi kèm **hạng vé 1**. Khách hạng 1 ở các tầng cao, gần xuồng cứu sinh, và được ưu tiên lên xuồng trước. Hạng 1 sống 63,0%, còn hạng 3 chỉ 24,2%. Hạng vé (và vị trí cabin) là **biến gây nhiễu** tác động lên cả giá vé lẫn khả năng sống, nên giá vé chỉ "đi cùng" chứ không phải nguyên nhân.

Ví dụ tương tự là `CoCabin` (tương quan 0,32 với `Survived`). Việc có ghi số cabin không cứu được ai. Thông tin cabin chủ yếu được ghi cho khách hạng 1, và cabin của người sống sót cũng dễ được ghi lại hơn.