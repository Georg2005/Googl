import json  # модуль для роботи з JSON (збереження даних у файл)

# ім'я файлу, де будуть зберігатися задачі
FILENAME = "tasks.json"


def load_tasks():
    """
    Завантажує задачі з файлу.
    Якщо файл не існує або порожній -- повертає пустий список.
    """
    try:
        with open(FILENAME, "r") as f:
            return json.load(f)  # читаємо JSON і перетворюємо в Python-список
    except:
        return []  # якщо помилка -- просто повертаємо пустий список


def save_tasks(tasks):
    """
    Зберігає список задач у файл.
    """
    with open(FILENAME, "w") as f:
        json.dump(tasks, f, indent=4)  # записуємо список у JSON з красивим форматуванням


def show_tasks(tasks):
    """
    Виводить список задач у консоль.
    """
    if not tasks:
        print("Немає задач.")  # якщо список порожній
        return

    # enumerate додає номер до кожної задачі (починаючи з 1)
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")


def add_task(tasks):
    """
    Додає нову задачу до списку.
    """
    task = input("Введи задачу: ")  # отримуємо текст від користувача
    tasks.append(task)              # додаємо в список
    save_tasks(tasks)               # одразу зберігаємо у файл
    print("Додано!")


def delete_task(tasks):
    """
    Видаляє задачу за номером.
    """
    show_tasks(tasks)  # спочатку показуємо список

    try:
        # користувач вводить номер задачі
        index = int(input("Номер задачі для видалення: ")) - 1

        tasks.pop(index)  # видаляємо елемент зі списку
        save_tasks(tasks) # оновлюємо файл
        print("Видалено!")

    except:
        # якщо введено неправильне число або сталася помилка
        print("Помилка!")


def main():
    """
    Головна функція програми (точка входу).
    """
    tasks = load_tasks()  # завантажуємо задачі при старті

    while True:
        # меню для користувача
        print("\n1. Показати задачі")
        print("2. Додати задачу")
        print("3. Видалити задачу")
        print("4. Вийти")

        choice = input("Обери: ")

        # обробка вибору
        if choice == "1":
            show_tasks(tasks)

        elif choice == "2":
            add_task(tasks)

        elif choice == "3":
            delete_task(tasks)

        elif choice == "4":
            break  # вихід з програми

        else:
            print("Невірний вибір!")


# перевірка: чи цей файл запущений напряму (а не імпортований)
if __name__ == "__main__":
    main()  # запускаємо програму
