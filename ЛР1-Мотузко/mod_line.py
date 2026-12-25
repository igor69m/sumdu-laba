def make_line(length: int = 20, step: int = 3) -> str:
    chars: list[str] = []
    for i in range(1, length + 1):
        chars.append("?" if i % step == 0 else "*")
    return "".join(chars)