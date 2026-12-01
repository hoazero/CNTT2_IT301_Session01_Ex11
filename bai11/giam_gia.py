
"""Áp dụng giảm giá hàng loạt cho gian hàng trên Shopee."""


def discounted_price(price, percent):
    """Trả về giá sau giảm, làm tròn xuống nghìn đồng và không thấp hơn 1.000đ."""
    if not 1 <= percent <= 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    raw_price = price * (100 - percent) // 100
    rounded_price = raw_price // 1000 * 1000

    return max(1000, rounded_price)


def apply_discount_in_place(prices, percent):
    """Giảm giá trực tiếp trên list prices, không tạo list mới."""
    if not 1 <= percent <= 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    for i in range(len(prices)):
        prices[i] = discounted_price(prices[i], percent)


def discounted_copy(prices, percent):
    """Trả về list mới chứa giá sau giảm, giữ nguyên list ban đầu."""
    if not 1 <= percent <= 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    return [discounted_price(price, percent) for price in prices]


def total_after_discount(prices, percent):
    """Tính tổng tiền sau giảm mà không tạo list mới."""
    if not 1 <= percent <= 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")

    total = 0

    for price in prices:
        total += discounted_price(price, percent)

    return total


if __name__ == "__main__":
    prices = [259000, 99000, 1490000, 1500]

    print("Giá 259.000đ giảm 15%:", discounted_price(259000, 15))

    preview = discounted_copy(prices, 15)
    print("Xem trước:", preview, "| giá gốc:", prices)

    print("Tổng nếu mua mỗi món một cái:", total_after_discount(prices, 15))

    print("Áp dụng tại chỗ trả về:", apply_discount_in_place(prices, 15))
    print("Giá sau khi áp dụng:", prices)

    print("Gian hàng trống:", discounted_copy([], 15), total_after_discount([], 15))

    try:
        discounted_copy(prices, 95)
    except ValueError as error:
        print("Giảm 95%:", error)
