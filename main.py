import json
from datetime import datetime  # модуль для работы с датой и временем

def load_tasks():
    try:
        with open("tasks.json", "r", encoding="utf-8") as file:
            tasks = json.load(file)  # превращаем текст JSON в список Python
            # проверяем что это список словарей - json.load может вернуть что угодно
            if isinstance(tasks, list) and all(isinstance(t, dict) for t in tasks):
                return tasks
            return []  # формат не тот - начинаем чисто
    except FileNotFoundError:
        return []  # файла нет - первый запуск
    except json.JSONDecodeError:
        return []  # файл повреждён - начинаем чисто

def save_tasks(tasks):
    with open("tasks.json", "w", encoding="utf-8") as file:
        json.dump(tasks, file,
            ensure_ascii=False,  # русский текст пишется нормально, не \u043a\u0443\u043f\u0438\u0442\u044c
            indent=2)            # отступы чтобы файл был читаемым вручную

def print_tasks(tasks):
    if not tasks:  # пустой список в Python это False
        print('Список пуст')
        return
    for i, task in enumerate(tasks, 1):  # enumerate с 1 - пользователь видит нумерацию с 1
        status = " (выполнено)" if task["done"] else ""
        # get() чтобы старые задачи без поля "created" не вызывали KeyError
        created = task.get("created", "нет даты")
        print(f"{i}. {task['text']}{status} | добавлено: {created}")

def main():
    tasks = load_tasks()  # грузим один раз при старте, дальше работаем с переменной в памяти

    print('''Привет, это to-do list!
    1 - список дел
    2 - удалить задачу
    3 - добавить задачу
    4 - отметить выполненной
    5 - редактировать задачу
    0 - выйти''')

    while True:  # бесконечный цикл, выход только через break
        operation = input('Ваше действие: ')
        try:
            operation = int(operation)  # защита от букв на верхнем уровне

            if operation == 0:
                save_tasks(tasks)
                print("Пока!")
                break  # единственный выход из цикла

            elif operation == 1:
                print_tasks(tasks)

            elif operation == 2:
                if not tasks:
                    print('Список пуст, нечего удалять.')
                    continue  # возвращаемся в начало цикла
                print_tasks(tasks)
                task_number = input('Номер задачи для удаления: ')
                try:
                    idx = int(task_number) - 1  # -1 потому что список с 0, пользователь видит с 1
                    if 0 <= idx < len(tasks):   # проверка что индекс в пределах списка
                        removed = tasks.pop(idx)  # pop удаляет и возвращает элемент
                        save_tasks(tasks)
                        print(f"Удалено: '{removed['text']}'")
                    else:
                        print("Задачи с таким номером нет")
                except ValueError:
                    print('Ошибка: введите число')

            elif operation == 3:
                new_task = input('Текст задачи: ').strip()  # strip() убирает пробелы по краям
                if not new_task:  # защита от пустого ввода - нажал Enter без текста
                    print('Ошибка: задача не может быть пустой')
                    continue
                tasks.append({
                    "text": new_task,
                    "done": False,  # новая задача всегда невыполнена
                    "created": datetime.now().strftime("%d.%m.%Y %H:%M")  # дата и время создания
                })
                save_tasks(tasks)  # сохраняем сразу после изменения
                print("Задача добавлена!")

            elif operation == 4:
                if not tasks:
                    print('Список пуст.')
                    continue
                print_tasks(tasks)
                task_number = input('Номер выполненной задачи: ')
                try:
                    idx = int(task_number) - 1
                    if 0 <= idx < len(tasks):
                        if not tasks[idx]["done"]:  # проверяем булевый флаг
                            tasks[idx]["done"] = True  # меняем False на True
                            # записываем дату выполнения
                            tasks[idx]["completed"] = datetime.now().strftime("%d.%m.%Y %H:%M")
                            save_tasks(tasks)
                            print(f"Задача №{idx+1} выполнена!")
                        else:
                            print("Эта задача уже выполнена.")
                    else:
                        print("Задачи с таким номером не существует.")
                except ValueError:
                    print('Ошибка: введите число')

            elif operation == 5:  # редактирование - новая операция
                if not tasks:
                    print('Список пуст.')
                    continue
                print_tasks(tasks)
                task_number = input('Номер задачи для редактирования: ')
                try:
                    idx = int(task_number) - 1
                    if 0 <= idx < len(tasks):
                        # показываем текущий текст чтобы пользователь видел что меняет
                        new_text = input(f'Новый текст (сейчас: {tasks[idx]["text"]}): ').strip()
                        if not new_text:  # защита от пустого ввода
                            print('Ошибка: текст не может быть пустым')
                            continue
                        tasks[idx]["text"] = new_text  # меняем текст прямо в списке по индексу
                        save_tasks(tasks)
                        print("Задача обновлена!")
                    else:
                        print("Задачи с таким номером не существует.")
                except ValueError:
                    print('Ошибка: введите число')

            else:
                print('Ошибка: выберите действие от 0 до 5')

        except ValueError:
            print('Ошибка: введите число.')

if __name__ == "__main__":
    main()