def merge_with_vowels(base: set[str] | None = None) -> set[str]:
    base_set = set(base) if base is not None else {"c", "d"}
    vowels = {"a", "e", "i", "o", "u", "y"}
    try:
        merged = base_set | vowels
    except TypeError:
        as_list = list(base_set) + list(vowels)
        merged = set(as_list)
    return merged


def main() -> None:
    base_set = {"c", "d"}
    result = merge_with_vowels(base_set)
    print("Початкова множина:", sorted(base_set))
    print("Результат (множина):", set(sorted(result)))


if __name__ == "__main__":
    main()