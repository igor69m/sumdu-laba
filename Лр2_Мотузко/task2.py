def remove_element(items: list[str], target: str) -> tuple[list[str], bool]:
    result = items.copy()
    if target in result:
        result.remove(target)
        return result, True
    return result, False


def main() -> None:
    raw = input("Введи елементи списку через пробіл: ").strip()
    items = raw.split() if raw else []
    print("Початковий список:", items)

    target = input("Введи елемент для видалення: ").strip()
    updated, removed = remove_element(items, target)
    if removed:
        print("Оновлений список:", updated)
    else:
        print("Такого елемента немає в списку:", updated)


if __name__ == "__main__":
    main()