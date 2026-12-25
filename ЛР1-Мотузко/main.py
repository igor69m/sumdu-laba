from mod_line import make_line
from mod_trig import trig_identity


def main() -> None:
    while True:
        print("\n1 - Обчислити y = sin^2(x) + cos^2(x)")
        print("2 - Вивести лінію з '*' (кожен 3-й -> '?')")
        print("0 - Вихід")
        choice = input("Обери дію: ").strip()

        if choice == "1":
            try:
                x = float(input("Введи x (в радіанах): ").strip().replace(",", "."))
                print(f"y = {trig_identity(x)}")
            except ValueError:
                print("Помилка: потрібен числовий x.")
        elif choice == "2":
            print(make_line(20, 3))
        elif choice == "0":
            break
        else:
            print("Невірний пункт меню.")


if __name__ == "__main__":
    main()