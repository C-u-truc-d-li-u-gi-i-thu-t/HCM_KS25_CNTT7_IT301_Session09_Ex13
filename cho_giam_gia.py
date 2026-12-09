"""Gợi ý "chờ giá giảm" trên trang theo dõi giá sản phẩm Tiki."""


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def wait_days_v1(prices):
    """List: phần tử thứ i là số ngày từ ngày i tới ngày gần nhất sau đó có giá THẤP HƠN hẳn; không có thì 0."""
    result = [0] * len(prices)

    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            if prices[j] < prices[i]:
                result[i] = j - i
                break

    return result


def wait_days_v2(prices):
    """Cùng kết quả với wait_days_v1, cài theo giải pháp thứ hai."""
    result = [0] * len(prices)
    stack = []

    for i in range(len(prices) - 1, -1, -1):
        # Giá bằng hoặc cao hơn cũng không phải ngày giảm giá
        while stack and prices[stack[-1]] >= prices[i]:
            stack.pop()

        if stack:
            result[i] = stack[-1] - i

        stack.append(i)

    return result


def wait_message(prices, day):
    """Gợi ý cho khách đang xem sản phẩm ở ngày day (đếm từ 1), dùng giải pháp đã chọn."""
    if not isinstance(day, int) or day < 1 or day > len(prices):
        return "Ngày không hợp lệ."

    index = day -1
    wait = wait_days_v2(prices)

    if wait[index] == 0:
        return f"Ngày {day} ({money(prices[index])}đ): chưa có ngày nào sau đó rẻ hơn."
    cheaper_day = day + wait[index]
    cheaper_price = prices[cheaper_day - 1]

    return (
        f"Ngày {day} ({money(prices[index])}đ): giá thấp hơn sau "
        f"{wait[index]} ngày (ngày {cheaper_day}, {money(cheaper_price)}đ)."
    )

if __name__ == "__main__":
    history = [129000, 125000, 135000, 140000, 119000, 119000, 139000, 99000]
    print(wait_days_v2(history))
    for day in (1, 3, 5, 8, 9):
        print(wait_message(history, day))
    long = [(k * 7919) % 100003 + 50000 for k in range(200000)]
    print("200.000 ngày, ngày đầu:", wait_message(long, 1))
