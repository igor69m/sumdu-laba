def calc_x(a: float, b: float) -> float:
    if a > b:
        return 2 * a + b
    if a == b:
        return -2.0
    return (a - 5) / b


def build_diamond(n: int) -> str:
    if not (1 <= n <= 10):
        raise ValueError("N має бути від 1 до 10")

    lines: list[str] = []
    for i in range(1, n + 1):
        pad = " " * (n - i)
        row = " ".join(str(i) for _ in range(i))
        lines.append(f"{pad}{row}")

    for i in range(n - 1, 0, -1):
        pad = " " * (n - i)
        row = " ".join(str(i) for _ in range(i))
        lines.append(f"{pad}{row}")

    return "\n".join(lines)


def read_range_float(name: str, low: float = 1.0, high: float = 100.0) -> float:
    while True:
        raw = input(f"Введи {name} ({low}..{high}): ").strip().replace(",", ".")
        try:
            val = float(raw)
        except ValueError:
            print("Помилка: введи число.")
            continue
        if low <= val <= high:
            return val
        print(f"Помилка: {name} має бути в межах від {low} до {high}.")


def main() -> None:
    a = read_range_float("a")
    b = read_range_float("b")
    print(f"X = {calc_x(a, b)}")

    while True:
        try:
            n = int(input("Введи N (1..10) для ромба: ").strip())
            print(build_diamond(n))
            break
        except ValueError as e:
            print("Помилка:", e)


if __name__ == "__main__":
    main()