import task1
import task2
import task3


def main() -> None:
    while True:
        print("\n1 - Завдання 1 (слово на 'к')")
        print("2 - Завдання 2 (видалення елемента зі списку)")
        print("3 - Завдання 3 (множина + голосні)")
        print("0 - Вихід")
        choice = input("Обери завдання: ").strip()

        if choice == "1":
            task1.main()
        elif choice == "2":
            task2.main()
        elif choice == "3":
            task3.main()
        elif choice == "0":
            break
        else:
            print("Невірний пункт меню.")


if __name__ == "__main__":
    main()