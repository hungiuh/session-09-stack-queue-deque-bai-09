# Phân tích và thiết kế: công thức giá hậu tố

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Lỗi / trả về trong các bẫy |
|---|---|---|---|
| `evaluate` | `formula: str`, công thức hậu tố gồm số nguyên, phép tính `+ - * /` và khoảng trắng | `int`: giá trị cuối cùng | Rỗng; thiếu số; thừa số; chia cho 0; ký hiệu lạ đều báo `ValueError` |
| `price_message` | `formula: str` | Chuỗi `Giá: <số tiền>đ` | Chuỗi `Lỗi công thức: <thông báo>` |

## 2. Chạy tay 500000 500000 10 * 100 / -

| Phần tử | Ngăn xếp sau phần tử |
|---|---|
| `500000` | `[500000]` |
| `500000` | `[500000, 500000]` |
| `10` | `[500000, 500000, 10]` |
| `*` | `[500000, 5000000]` |
| `100` | `[500000, 5000000, 100]` |
| `/` | `[500000, 50000]` |
| `-` | `[450000]` |

## 3. Vị trí phát hiện từng loại lỗi

- **Rỗng:** trước khi duyệt token, nếu chuỗi rỗng hoặc chỉ gồm khoảng trắng.
- **Thiếu số:** ngay khi gặp `+`, `-`, `*`, `/` mà ngăn xếp còn ít hơn hai số.
- **Thừa số:** sau khi duyệt hết công thức mà ngăn xếp không còn đúng một số.
- **Chia cho 0:** ngay khi gặp `/` và số bên phải bằng 0.
- **Ký hiệu lạ:** khi token không phải phép tính và `int(token)` không chuyển được, ví dụ `x`, `12a`, `1.5`, `^`.

## 4. Thứ tự hai số

Số được `pop` trước là số bên phải vì phép tính hậu tố ghi toán hạng trái trước rồi toán hạng phải. Nếu đảo thứ tự:

- `10 3 -` thành `3 - 10 = -7` thay vì `7`.
- `10 3 /` thành `3 / 10`, làm tròn xuống thành `0` thay vì `3`.

## 5. Chuyển đổi công thức

`(120000 - 15000) * 2` chuyển sang hậu tố là `120000 15000 - 2 *`; kết quả là `210000`, bằng `Giá: 210.000đ`.

## 6. Bộ dữ liệu thử

| Công thức | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `120000 2 * 15000 -` | `225000` | `225000` |
| `500000 500000 10 * 100 / -` | `450000` | `450000` |
| `   7   -2   * ` | `-14` | `-14` |
| `120000 * 2` | `Thiếu số cho phép tính *` | `Thiếu số cho phép tính *` |
| `120000 2 3 *` | `Thừa số, công thức chưa hoàn chỉnh` | `Thừa số, công thức chưa hoàn chỉnh` |
| `100000 0 /` | `Chia cho 0` | `Chia cho 0` |
| `120000 2 x` | `Ký hiệu không hợp lệ: x` | `Ký hiệu không hợp lệ: x` |
| `12a` | `Ký hiệu không hợp lệ: 12a` | `Ký hiệu không hợp lệ: 12a` |
| `1.5 2 *` | `Ký hiệu không hợp lệ: 1.5` | `Ký hiệu không hợp lệ: 1.5` |
| ` ` | `Công thức rỗng` | `Công thức rỗng` |

## 7. Độ phức tạp

Với `n` phần tử:

- Thời gian: `O(n)`, mỗi phần tử được duyệt đúng một lần và phép `append`, `pop` của ngăn xếp là `O(1)`.
- Bộ nhớ phụ: `O(n)`, trường hợp xấu nhất ngăn xếp chứa `n` số khi công thức không có phép tính.
