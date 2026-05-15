import json

# Работа с файлом
def load_tasks():
    """Загружает список задач из JSON-файла. Возвращает список словарей."""
    try:
        with open("tasks.json", "r", encoding="utf-8") as file:
            tasks = json.load(file)  # загружаем список задач из JSON
            # Проверяем, что tasks - это список, и каждый элемент - словарь
            if isinstance(tasks, list) and all(isinstance(t, dict) for t in tasks):
                return tasks
            else:
                # Если формат не тот, начинаем с чистого списка
                return []
    except (FileNotFoundError, json.JSONDecodeError):
        # Если файла нет или он повреждён - начинаем с пустого списка
        return []

def save_tasks(tasks):
    """Сохраняет список задач в JSON-файл."""
    with open("tasks.json", "w", encoding="utf-8") as file:
        # Сохраняем список задач в формате JSON с отступами для читаемости
        json.dump(tasks, file, ensure_ascii=False, indent=2)

# Вывод задач
def print_tasks(tasks):
    """Выводит задачи в консоль с нумерацией и статусом выполнения."""
    if not tasks:
        print('Список пуст')
        return
    for i, task in enumerate(tasks, 1):
        status = " (выполнено)" if task["done"] else ""
        print(f"{i}. {status} {task['text']}")

def main():
    tasks = load_tasks()  # Загружаем задачи при старте

    # Приветственное меню программы
    print('''Привет, это to-do list! Вот список доступных действий:
    1 - проверить ваш список дел
    2 - удалить что-либо из списка дел
    3 - добавить что-либо в список дел
    4 - пометить задачу как выполненную
    0 - выйти''')

    # Основной цикл программы
    while True:
        operation = input('Ваше действие: ')
        try:
            operation = int(operation)

            if operation == 0:
                save_tasks(tasks)  # Сохраняем задачи перед выходом
                print("Пока!")
                break

            elif operation == 1:  # Проверить список
                print_tasks(tasks)

            elif operation == 2:  # Удалить задачу
                if not tasks:
                    print('Список пуст, нечего удалять.')
                    continue
                print_tasks(tasks)
                remove = input('Введите номер задачи, которую вы хотите удалить: ')
                try:
                    idx = int(remove) - 1
                    if 0 <= idx < len(tasks):
                        removed_task = tasks.pop(idx)
                        save_tasks(tasks)
                        print(f"Задание '{removed_task['text']}' удалено")
                    else:
                        print("Задачи с таким номером нет")
                except ValueError:
                    print('Ошибка: введите числовое значение')

            elif operation == 3:  # Добавить задачу
                appending = input('Какую задачу вы хотите добавить: ')
                tasks.append({"text": appending, "done": False})
                save_tasks(tasks)
                print("Задача добавлена!")

            elif operation == 4:  # Отметить как выполненную
                if not tasks:
                    print('Список пуст, нечего выполнять.')
                    continue
                print_tasks(tasks)
                complete = input('Введите номер задачи, которую выполнили: ')
                try:
                    index = int(complete) - 1
                    if 0 <= index < len(tasks):
                        # Проверяем булевый флаг
                        if not tasks[index]["done"]:
                            tasks[index]["done"] = True
                            save_tasks(tasks)
                            print(f"Задача №{index+1} выполнена!")
                        else:
                            print("Эта задача уже была выполнена ранее.")
                    else:
                        print("Задачи с таким номером не существует.")
                except ValueError:
                    print('Ошибка: введите числовое значение')

            else:
                print('Ошибка: выберите действие от 0 до 4')
        except ValueError:
                print('Ошибка: введите число.')

if __name__ == "__main__":
    main()