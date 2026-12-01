
# Phân tích và thiết kế: giảm giá hàng loạt

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về / báo lỗi trong các bẫy |
|---|---|---|---|
| `discounted_price(price, percent)` | `price`: int; `percent`: int | Số nguyên là giá sau giảm, làm tròn xuống nghìn đồng, tối thiểu 1.000đ. | Nếu percent ngoài khoảng 1–90: báo `ValueError` với thông báo quy định. |
| `apply_discount_in_place(prices, percent)` | `prices`: list[int]; `percent`: int | `None`, đồng thời thay đổi trực tiếp các phần tử trong list. | Percent sai: báo `ValueError`, list không thay đổi. List rỗng: trả về `None`. |
| `discounted_copy(prices, percent)` | `prices`: list[int]; `percent`: int | List mới chứa giá sau giảm, giữ nguyên thứ tự. | Percent sai: báo `ValueError`, list gốc không đổi. List rỗng: trả về `[]`. |
| `total_after_discount(prices, percent)` | `prices`: list[int]; `percent`: int | Số nguyên là tổng giá sau giảm. | Percent sai: báo `ValueError`. List rỗng: trả về `0`. |

Thông báo lỗi chính xác:

`Phần trăm giảm phải từ 1 đến 90.`

## 2. Công thức làm tròn xuống đến nghìn đồng

Công thức sử dụng phép tính số nguyên:

```python
raw_price = price * (100 - percent) // 100
rounded_price = raw_price // 1000 * 1000
result = max(1000, rounded_price)
```

Giải thích:
- Bước 1: Tính giá sau giảm bằng phép chia nguyên.
- Bước 2: Chia nguyên cho 1.000 rồi nhân lại 1.000 để làm tròn xuống.
- Bước 3: Dùng `max()` để bảo đảm giá không thấp hơn 1.000đ.

Với mức giảm 15%:

| Giá gốc | Giảm 15% | Sau làm tròn |
|---:|---:|---:|
| 259.000 | 220.150 | 220.000 |
| 99.000 | 84.150 | 84.000 |
| 1.500 | 1.275 | 1.000 |

## 3. Hình các list trong bộ nhớ sau mỗi hàm

Quy ước: Mỗi ô vuông là một list riêng biệt, mũi tên thể hiện biến trỏ tới list.

### 3.1. Hàm `apply_discount_in_place(prices, 15)`

Trước khi gọi:

```text
prices ──────► [259000, 99000, 1490000, 1500]
```

Sau khi gọi:

```text
prices ──────► [220000, 84000, 1266000, 1000]
```

- Chỉ có 1 list trong bộ nhớ.
- Các phần tử được thay đổi trực tiếp.
- Không tạo list mới.

### 3.2. Hàm `discounted_copy(prices, 15)`

Sau khi gọi:

```text
prices  ─────► [259000, 99000, 1490000, 1500]
                 (List gốc)

preview ─────► [220000, 84000, 1266000, 1000]
                 (List mới)
```

- Có 2 list trong bộ nhớ.
- `prices` trỏ tới list gốc.
- `preview` trỏ tới list mới.
- List gốc không bị thay đổi.

### 3.3. Hàm `total_after_discount(prices, 15)`

Trong khi tính:

```text
prices ─────► [259000, 99000, 1490000, 1500]

total = 1571000
```

- Chỉ có 1 list trong bộ nhớ.
- `total` là một biến số nguyên.
- Không tạo list trung gian.

## 4. Độ phức tạp

Gọi `n` là số sản phẩm trong gian hàng.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `discounted_price` | O(1) | O(1) |
| `apply_discount_in_place` | O(n) | O(1) |
| `discounted_copy` | O(n) | O(n) |
| `total_after_discount` | O(n) | O(1) |

### Vì sao màn hình "Áp dụng" không dùng `discounted_copy` rồi gán đè?

Vì `discounted_copy` tạo thêm một list mới chứa toàn bộ giá sau giảm. Với 200.000 sản phẩm, chương trình phải cấp phát thêm bộ nhớ cho 200.000 phần tử.

Trong khi đó, màn hình "Áp dụng" chỉ cần thay đổi giá trực tiếp trên list ban đầu. Sử dụng `apply_discount_in_place` giúp tiết kiệm bộ nhớ phụ, chỉ cần O(1).

## 5. Số lần kiểm tra percent; list có bị giảm giá dở dang không?

### Câu 1: Với gian hàng 200.000 sản phẩm, phép kiểm tra percent chạy bao nhiêu lần trong `discounted_copy`?

- Hàm `discounted_price` được gọi một lần cho mỗi sản phẩm.
- Có 200.000 sản phẩm nên phép kiểm tra `percent` chạy 200.000 lần.
- Mỗi lần kiểm tra có độ phức tạp O(1).
- Tổng độ phức tạp vẫn là O(n), không làm thay đổi Big-O.

### Câu 2: Nếu percent sai, hàm áp dụng tại chỗ có để lại list bị giảm giá một nửa không? Vì sao?

Không, nếu chương trình kiểm tra `percent` ngay đầu hàm `apply_discount_in_place`, trước khi bắt đầu vòng lặp.

Ví dụ:

```python
def apply_discount_in_place(prices, percent):
    if not 1 <= percent <= 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    for i in range(len(prices)):
        prices[i] = discounted_price(prices[i], percent)
```

Khi percent không hợp lệ:
- Chương trình phát hiện lỗi ngay đầu hàm.
- Ném `ValueError`.
- Vòng lặp không được thực hiện.
- List ban đầu được giữ nguyên, không bị giảm giá dở dang.

**Kết luận:** Giải pháp sử dụng `apply_discount_in_place` để tiết kiệm bộ nhớ, `discounted_copy` để xem trước mà không làm thay đổi dữ liệu gốc và `total_after_discount` để tính tổng mà không tạo list trung gian.
