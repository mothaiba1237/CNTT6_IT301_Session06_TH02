## 1. Phân tích và thiết kế chức năng

### 1.1. make_hall(rows, cols)

- Input: Số hàng `rows`, số ghế mỗi hàng `cols`.
- Output: Một list hai chiều chứa các ghế trống `"."`.
- Mỗi hàng phải là một list riêng biệt.

Trường hợp bình thường:

```python
make_hall(2, 3)
```

Kết quả:

```python
[
    [".", ".", "."],
    [".", ".", "."]
]
```

Trường hợp dữ liệu sai:

- rows = 0 hoặc lớn hơn 26.
- cols = 0 hoặc lớn hơn 30.
- rows hoặc cols không phải số nguyên.

Kết quả: báo `ValueError("Kích thước phòng không hợp lệ")`.

### 1.2. parse_seat(hall, text)

- Input: Sơ đồ ghế và tên ghế, ví dụ `"C5"`.
- Output: Bộ chỉ số `(chỉ số hàng, chỉ số ghế)` tính từ 0.

Ví dụ:

```python
parse_seat(hall, "C5")
```

Kết quả:

```python
(2, 4)
```

Các trường hợp sai:

| Input | Kết quả |
|---|---|
| `"5B"` | Ghế không hợp lệ |
| `"CC5"` | Ghế không hợp lệ |
| `""` | Ghế không hợp lệ |
| `"F1"` | Ghế ngoài phòng chiếu |
| `"A11"` | Ghế ngoài phòng chiếu |
| `"A0"` | Ghế ngoài phòng chiếu |

Tên ghế được phép viết thường và có khoảng trắng ở hai đầu.

### 1.3. book(hall, text)

- Input: Sơ đồ ghế và tên ghế cần đặt.
- Output: Tên ghế chuẩn viết hoa.
- Thay trạng thái ghế từ `"."` thành `"X"`.

Ví dụ:

```python
book(hall, "a5")
```

Kết quả:

```text
A5
```

Nếu ghế đã được đặt:

```text
Ghế A5 đã có người đặt
```

### 1.4. cancel(hall, text)

- Input: Sơ đồ ghế và tên ghế cần hủy.
- Output: Tên ghế chuẩn viết hoa.
- Thay trạng thái ghế từ `"X"` thành `"."`.

Nếu ghế chưa được đặt:

```text
Ghế C6 chưa được đặt
```

### 1.5. free_count(hall)

- Input: Sơ đồ phòng chiếu.
- Output: Bộ `(số ghế trống, tổng số ghế)`.

Với phòng mẫu 5 hàng x 10 ghế, có 6 ghế đã đặt:

```python
(44, 50)
```

### 1.6. find_block(hall, k)

- Input: Sơ đồ ghế và số người `k`.
- Output: Bộ tên ghế đầu và cuối của khối ghế trống đầu tiên.
- Nếu không tìm được thì trả về `None`.

Ví dụ:

```python
find_block(hall, 3)
```

Kết quả:

```python
("A5", "A7")
```

Các trường hợp đặc biệt:

- k = 10: có thể tìm được cả hàng B từ B1 đến B10.
- Khối ghế nằm cuối hàng: vẫn phải tìm được.
- Không đủ ghế liền nhau: trả về `None`.
- k ngoài khoảng 1–10: chương trình menu thông báo lỗi.

Mỗi hàng được duyệt một lượt, không ghép ghế giữa hai hàng.

## 2. Sơ đồ tham chiếu list hai chiều

### 2.1. Cách tạo sai

```python
hall = [["."] * 3] * 2
```

Sơ đồ tham chiếu:

```text
hall
  |
  +---- ô 0 ----+
  |             |
  +---- ô 1 ----+----> Cùng một list con
                       [".", ".", "."]
```

Kiểm chứng:

```python
print(hall[0] is hall[1])
```

Kết quả:

```text
True
```

Khi thay đổi một ghế ở hàng đầu, hàng thứ hai cũng thay đổi vì cả hai cùng tham chiếu đến một list con.

### 2.2. Cách tạo đúng

```python
hall = [["."] * 3 for _ in range(2)]
```

Sơ đồ tham chiếu:

```text
hall
  |
  +---- ô 0 ------> [".", ".", "."]
  |
  +---- ô 1 ------> [".", ".", "."]
```

Kiểm chứng:

```python
print(hall[0] is hall[1])
```

Kết quả:

```text
False
```

Mỗi hàng có một list riêng nên đặt ghế ở hàng này không làm thay đổi hàng khác.

## 3. Công thức đổi tên ghế thành chỉ số

Ví dụ tên ghế `C5`:

- Chỉ số hàng = mã ASCII của chữ C trừ mã ASCII của A.
- Chỉ số ghế = số ghế trừ 1.

Công thức:

```python
row_index = ord(text[0]) - ord("A")
col_index = int(text[1:]) - 1
```

Với C5:

```text
row_index = 2
col_index = 4
```

Truy cập:

```python
hall[2][4]
```

## 4. Độ phức tạp Big-O

Gọi:

- R: số hàng.
- C: số ghế mỗi hàng.

| Hàm | Độ phức tạp | Giải thích |
|---|---|---|
| make_hall | O(R × C) | Tạo R hàng, mỗi hàng C ghế |
| parse_seat | O(1) | Tính chỉ số và kiểm tra phạm vi |
| book | O(1) | Kiểm tra và cập nhật một ghế |
| cancel | O(1) | Kiểm tra và cập nhật một ghế |
| free_count | O(R × C) | Duyệt tất cả ghế |
| find_block | O(R × C) | Mỗi hàng duyệt tối đa C ghế |

Bộ nhớ của sơ đồ ghế là O(R × C).

## 5. Luồng chương trình

1. Khởi tạo phòng mẫu 5 hàng x 10 ghế.
2. Đặt sẵn các ghế A3, A4, C5, C6, C7 và E1.
3. Hiển thị menu chính.
4. Nhận lựa chọn từ người dùng.
5. Nếu chọn 1:
   - In sơ đồ ghế.
   - Đếm và hiển thị số ghế trống.
6. Nếu chọn 2:
   - Nhập tên ghế.
   - Kiểm tra và đặt ghế.
   - Nếu lỗi, hiển thị thông báo lỗi.
7. Nếu chọn 3:
   - Nhập tên ghế.
   - Kiểm tra và hủy ghế.
   - Nếu lỗi, hiển thị thông báo lỗi.
8. Nếu chọn 4:
   - Nhập số người.
   - Kiểm tra số người từ 1 đến 10.
   - Tìm khối ghế trống liền nhau đầu tiên.
   - Hiển thị gợi ý hoặc thông báo không đủ ghế.
9. Nếu chọn 5:
   - Hiển thị lời chào tạm biệt.
   - Kết thúc chương trình.
10. Nếu lựa chọn không hợp lệ:
    - Hiển thị thông báo lỗi.
    - Tiếp tục menu.
