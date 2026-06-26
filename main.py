import os
from datetime import datetime

def save_to_history(operation: str, result: float):
    """
    Шаг 1.1: Функция сохранения истории.
    Принимает строку операции (например, "5.0 + 3.0") и число-результат.
    'with open' автоматически закрывает файл после записи, предотвращая утечки памяти.
    Флаг 'a' (append) указывает, что новые записи добавляются в конец файла, не затирая старые.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    record = f"[{timestamp}] {operation} = {result}\n"
    with open("history.txt", "a", encoding="utf-8") as file:
        file.write(record)

def show_history():
    """
    Шаг 1.2: Функция чтения истории.
    Сначала проверяет, существует ли файл и есть ли в нем данные (os.path.getsize).
    Если файла нет или он пуст, красиво сообщает об этом пользователю, чтобы программа не выдавала ошибку.
    """
    if not os.path.exists("history.txt") or os.path.getsize("history.txt") == 0:
        print("\n=== История операций пуста ===")
        return
    
    print("\n=== История операций ===")
    with open("history.txt", "r", encoding="utf-8") as file:
        print(file.read().strip())

# =====================================================================
# Шаг 1.3: ФУНКЦИИ, СГЕНЕРИРОВАННЫЕ С ПОМОЩЬЮ ИИ (ChatGPT/Cursor)
# (Именно эти промпты и код вы будете вставлять в свой итоговый отчет!)
# =====================================================================

def get_number_input(prompt: str) -> float:
    """
    Промпт для ИИ: "Напиши функцию на Python для безопасного ввода чисел. 
    Функция должна запрашивать ввод, пока пользователь не введет корректное 
    число, заменять запятые на точки и обрабатывать ошибку ValueError."
    """
    while True:
        try:
            # .replace(",", ".") позволяет программе принимать числа вида '5,5' и '5.5'
            return float(input(prompt).replace(",", "."))
        except ValueError:
            print("Ошибка: Пожалуйста, введите корректное число (буквы и спецсимволы вводить нельзя).")

def safe_divide(a: float, b: float) -> float | None:
    """
    Промпт для ИИ: "Напиши функцию на Python для деления двух чисел 
    с обработкой исключения деления на ноль ZeroDivisionError."
    """
    try:
        return a / b
    except ZeroDivisionError:
        print("Ошибка: Деление на ноль математически невозможно!")
        return None

# =====================================================================

def main():
    """
    Шаг 1.4: Главный цикл программы (Консольное меню).
    Будет выполняться бесконечно (while True), пока пользователь не выберет пункт 6.
    """
    while True:
        print("\n" + "="*35)
        print("    КОНСОЛЬНЫЙ КАЛЬКУЛЯТОР (ИИ-ПРОЕКТ) ")
        print("="*35)
        print("1. Сложение (+)")
        print("2. Вычитание (-)")
        print("3. Умножение (*)")
        print("4. Деление (/)")
        print("5. Просмотр истории операций")
        print("6. Выход из программы")
        
        choice = input("\nВыберите действие (1-6): ").strip()
        
        if choice == '6':
            print("Программа успешно завершена. Удачи на проверке!")
            break
        elif choice == '5':
            show_history()
            continue
        elif choice not in ['1', '2', '3', '4']:
            print("Ошибка: Некорректный пункт меню. Выберите число от 1 до 6.")
            continue
            
        # Если пользователь выбрал арифметическое действие, запрашиваем числа
        num1 = get_number_input("Введите первое число: ")
        num2 = get_number_input("Введите второе число: ")
        
        # Шаг 1.5: Обработка арифметики и запись в логи
        if choice == '1':
            res = num1 + num2
            op = f"{num1} + {num2}"
            print(f"Результат: {res}")
            save_to_history(op, res)
            
        elif choice == '2':
            res = num1 - num2
            op = f"{num1} - {num2}"
            print(f"Результат: {res}")
            save_to_history(op, res)
            
        elif choice == '3':
            res = num1 * num2
            op = f"{num1} * {num2}"
            print(f"Результат: {res}")
            save_to_history(op, res)
            
        elif choice == '4':
            # Вызываем ИИ-функцию безопасного деления
            res = safe_divide(num1, num2)
            if res is not None:
                op = f"{num1} / {num2}"
                print(f"Результат: {res}")
                save_to_history(op, res)

if __name__ == "__main__":
    main()
