import re


def find_word_starting_with_k(sentence: str) -> str | None:
    words = re.findall(r"[А-Яа-яІіЇїЄєҐґA-Za-z']+", sentence)
    for word in words:
        if word.lower().startswith("к"):
            return word
    return None


def read_sentence(min_words: int = 7) -> str:
    while True:
        sentence = input(f"Введи речення (щонайменше {min_words} слів): ").strip()
        words = re.findall(r"[А-Яа-яІіЇїЄєҐґA-Za-z']+", sentence)
        if len(words) >= min_words:
            return sentence
        print(f"Помилка: слів {len(words)}, а потрібно щонайменше {min_words}.")


def main() -> None:
    sentence = read_sentence(7)
    found = find_word_starting_with_k(sentence)
    if found:
        print(f"Слово на 'к': {found}")
    else:
        print("Слів, які починаються на 'к', не знайдено.")


if __name__ == "__main__":
    main()