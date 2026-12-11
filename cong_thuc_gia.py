"""Tính giá khuyến mãi theo công thức hậu tố của bộ phận marketing Tiki."""


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn, ví dụ 225000 thành "225.000"."""
    sign = "-" if amount < 0 else ""
    return sign + f"{abs(amount):,}".replace(",", ".")


OPS = "+-*/"


def evaluate(formula):
    """Giá trị số nguyên của công thức hậu tố; công thức sai báo ValueError với thông báo đúng đặc tả."""
    if not isinstance(formula, str) or not formula.strip():
        raise ValueError("Công thức rỗng")

    stack = []
    for token in formula.split():
        if token in OPS:
            if len(stack) < 2:
                raise ValueError(f"Thiếu số cho phép tính {token}")

            right = stack.pop()
            left = stack.pop()
            if token == "+":
                stack.append(left + right)
            elif token == "-":
                stack.append(left - right)
            elif token == "*":
                stack.append(left * right)
            else:
                if right == 0:
                    raise ValueError("Chia cho 0")
                stack.append(left // right)
            continue

        try:
            if token.startswith("-"):
                number_text = token[1:]
            else:
                number_text = token
            if not number_text or not number_text.isascii() or not number_text.isdigit():
                raise ValueError
            stack.append(int(token))
        except ValueError:
            raise ValueError(f"Ký hiệu không hợp lệ: {token}") from None

    if len(stack) != 1:
        raise ValueError("Thừa số, công thức chưa hoàn chỉnh")
    return stack[0]


def price_message(formula):
    """Dòng hiển thị cho người duyệt khuyến mãi."""
    try:
        return f"Giá: {money(evaluate(formula))}đ"
    except ValueError as error:
        return f"Lỗi công thức: {error}"


if __name__ == "__main__":
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    for formula in ("120000 2 * 15000 -", "500000 500000 10 * 100 / -", "  99000   ",
                    "120000 * 2", "120000 2 3 *", "100000 0 /", "120000 2 x", "", "5000 8000 -"):
        print(f"{formula!r:32} -> {price_message(formula)}")
