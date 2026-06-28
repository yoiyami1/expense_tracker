import json
import os

def start():
    print("Меню:")
    print("1. Добавить трату")
    print("2. Удалить трату")
    print("3. Показать все траты")
    print("4. Искать траты по категориям")
    print("5. Посчитать все траты")
    print("6. Статистика по категориям")
    print("7. Редактировать трату")
    print("8. Отсартировать траты по убыванию")
    print("9. Показать самую дорогую категорию")
    print("10. Выход")

def load_data():
    if not os.path.exists(DATA_FILE):
        return[]
    with open (DATA_FILE, "r", encoding='utf-8') as f:
        return json.load(f)
    
def save_data(data):
    with open (DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def add_expense(expenses):
    while True:
        try:
            amount = float(input("Введите расход (в рублях): "))
            if amount <= 0:
                print("Расходы не должны быть отрицательными или равны нулю")
                print()
            elif not amount:
                print("Расходы не могут быть пустым полем")
                print()
        except ValueError: 
            print("Пишите пожалуйста цифрами")
            print()
        else:
            category = input("Введите категорию, к которой относится расход: ").strip()
            if not category:
                print("Категория не может быть пустым полем")
                print()
            else:
                description = input("Введите описание к расходу(если нет описания, поставьте прочерк): ").strip()
                if not description:
                    print("Поле описания не может быть пустым. Если нет описания, поставьте прочерк")
                    print()
                else:
                    expenses.append({'amount': amount, 'category': category, 'description': description})
                    print(f"Расход на {category} успешно добавлен")
                    save_data(expenses)
                    option = input("Вы хотите добавить еще одину трату?(1 - да / 2 - нет): ")
                    if option == "1":
                        print()
                        continue
                    elif option == "2":
                        print()
                        break
                    else:
                        print("Неверный ввод")
                        print()
            
def show_all_expenses(expenses):
    if not expenses:
        print("Список трат пуст")
        print()
    else:
        print("Cписок трат")
        for index, expense in enumerate(expenses, start=1):
            print(f"{index}. Категория: {expense['category']}, Расход: {expense['amount']}, Описание: {expense['description']}")

def delete_expense(expenses):
    while True:
        category = input("Введите название категории, расход в которой желаете удалить: ").strip()
        if not category:
            print("Категория не может быть пустой")
            print()
        else:
            indices = [i for i,c in enumerate(expenses) if c['category'].lower() == category.lower()]
            if not indices:
                print(f"Категория {category} не найдена")
                print()
            else:
                if len(indices) > 1:
                    print(f"Найдено {len(indices)} расходов в категории {category}")
                    for idx, i in enumerate(indices, start=1):
                        print(f"{idx}. {expenses[i]["category"]}: {expenses[i]["amount"]} - {expenses[i]["description"]}")
                    choice = input("Введите номер для удаления (или 0 для того, чтобы удалить все): ").strip()
                    if choice == "0":
                        for i in sorted(indices,reverse=True):
                            deleted_ex = expenses.pop(i)
                            print(f'Удалены расходы в категории {deleted_ex['category']}')
                            save_data(expenses)
                            print()
                    else:
                        try:
                            num = int(choice) - 1
                            if 0 <= num < len(indices):
                                deleted_ex = expenses.pop(indices[num])
                                print(f"Удален в категории {deleted_ex['category']}")
                                save_data(expenses)
                                print()
                            else:
                                print("Неверный номер категории")
                                print()
                        except ValueError:
                            print("Некоректный ввод")
                            print()
                else:
                    deleted_ex = expenses.pop(indices[0])
                    print(f"Удален расход в категории {delete_expense['category']}")
                    save_data(expenses)
                    print()
        option = input("Вы хотите удалить еще одину трату?(1 - да / 2 - нет): ")
        if option == "1":
            continue
        elif option == "2":
            print()
            break
        else:
            print("Неверный ввод")
            print()

def search_by_category(expenses):
    query = input("Введите категорию для поиска: ").strip().lower()
    if not query:
        print("Запрос поиска не может быть пустым")
        print()
    else:
        found = [expense for expense in expenses if query in expense['category'].lower()]
        if not found:
            print("Трата не найдена")
            print()
        else:
            print("Результаты поиска: ")
            for expense in found:
                print(f"Категория: {expense['category']}, трата:{expense['amount']}, описание:{expense['description']}")

def calculating_all_amount(expenses):
    if not expenses:
        print("Нет трат для подсчета")
        print()
    else:
        calculating_amounts = sum(expense["amount"] for expense in expenses)
        print(f"Общая сумма всех трат: {calculating_amounts} ₽")

def statistics_by_category(expenses):
    if not expenses:
        print("Нет трат для составления статистики")
        print()
    else:
        stats = {}
        for expense in expenses:
            category = expense['category'].lower()
            stats[category] = stats.get(category, 0) + expense['amount']
        print("Суммы по категориям: ")
        for category, total in stats.items():
            print(f"{category}: {total} ₽")
        print() 
    
def edit_expense(expenses):
    if not expenses:
        print("Нет трат для редактирования")
    else:
        show_all_expenses(expenses)
        try:
            idx = int(input("Введите номер траты дя редактирования: ")) - 1
            if idx < 0 or idx >= len(expenses):
                print("Неверный номер")
            else:
                exp = expenses[idx]
                print(f'Текущие данные: {exp['category']} | {exp['amount']} руб. | {exp['description']}')
                new_category = input("Введите новую категорию или оставьте пустым, чтобы не менять: ").strip()
                if new_category:
                    exp['category'] = new_category
                new_amount = input("Введите новую сумму траты или оставьте пустым, чтобы не менять: ")
                try:
                    if new_amount:
                        amt = float(new_amount)
                        if amt <= 0:
                            print('Сумма должна быть больше нуля, оставлено прежнее значение')
                        else:
                            exp['amount'] = amt
                except ValueError:
                    print("Некоректное число, сумма не изменена")
                new_description  = input("Введите новое описание или оставьте пустым, чтобы не менять: ").strip()
                if new_description:
                    exp['description'] = new_description
                print("Трата обнавлена")
                save_data(expenses)
        except ValueError:
            print("Введите число")

def sort_expenses(expenses):
    if not expenses:
        print("Нет трат")
    else:
        sorted_expenses = sorted(expenses, key=lambda x: x['amount'], reverse=True)
        print("Траты по убыванию")
        total = 0
        for exp in sorted_expenses:
            print(f'{exp['category']}: {exp['amount']} руб. - {exp['description']}')
            total += exp['amount']
        print(f"ИТОГО: {total} руб.")

def most_expensive_category(expenses):
    if not expenses:
        print("Нет трат")
    else:
        cats = {}
        for exp in expenses:
            cats [exp['category']] = cats.get(exp['category'], 0) + exp['amount']
            max_cat = max(cats, key=cats.get)
        print(f"Самая затратная категория: {max_cat} - {cats[max_cat]} руб. ")

def main():
    expenses = load_data()
    print("Здраствуйте!")
    while True:
        start()
        choice = input("Выберите действие (1-7): ").strip()
        print()
        if choice == "1":
            print()
            add_expense(expenses)
            print()
        elif choice == "2":
            print()
            delete_expense(expenses)
            print()
        elif choice == "3":
            print()
            show_all_expenses(expenses)
            print()
        elif choice == "4":
            print()
            search_by_category(expenses)
            print()
        elif choice == "5":
            print()
            calculating_all_amount(expenses)
            print()
        elif choice == "6":
            print()
            statistics_by_category(expenses)
            print()
        elif choice == "7":
            print()
            edit_expense(expenses)
            print()
        elif choice == "8":
            print()
            sort_expenses(expenses)
            print()
        elif choice == "9":
            print()
            most_expensive_category(expenses)
            print()
        elif choice == "10":
            print("Досвидания!")
            save_data(expenses)
            break
        else:
            print("Неверный ввод")

DATA_FILE = 'expense_tracker_pro.json'

if __name__ == "__main__":
    main()