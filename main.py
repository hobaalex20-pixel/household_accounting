from database.database import init_db
from repositories.repositories import CategoryRepository, TransactionRepository
from services.services import AuthService, HouseholdService
from exporter import export_all_formats

def main():
    init_db()
    while True:
        print("\n=== ИС «Учет домашнего хозяйства» ===")
        print("1. Вход\n2. Регистрация\n0. Выход")
        choice = input("Выберите действие: ").strip()
        if choice == "1":
            try:
                user = AuthService.login(input("Логин: "), input("Пароль: "))
                user_menu(user)
            except ValueError as e:
                print(f"Ошибка: {e}")
        elif choice == "2":
            try:
                AuthService.register(input("Имя: "), input("Логин: "), input("Пароль: "))
                print("Регистрация успешна!")
            except ValueError as e:
                print(f"Ошибка: {e}")
        elif choice == "0":
            break

def user_menu(user):
    while True:
        print(f"\n--- Меню ({user.name}, роль: {user.role}) ---")
        print("1. Добавить доход/расход\n2. Показать все операции\n3. Показать баланс")
        if user.role == "admin":
            print("4. Добавить категорию\n5. Экспортировать данные (JSON/CSV/XML/YAML)")
        print("0. Выйти")
        choice = input("Выберите пункт: ").strip()
        try:
            if choice == "1":
                for c in CategoryRepository.get_all():
                    print(f"[{c.category_id}] {c.name} ({c.type}, лимит: {c.budget_limit})")
                HouseholdService.add_transaction(user.user_id, int(input("ID категории: ")), float(input("Сумма: ")), input("Описание: "))
                print("Операция добавлена.")
            elif choice == "2":
                for t in TransactionRepository.get_all_detailed():
                    print(f"{t.created_at} | {t.category_name} ({t.category_type}) | {t.amount} руб. | {t.description} [{t.user_name}]")
            elif choice == "3":
                s = HouseholdService.get_summary()
                print(f"Доходы: {s['income']} | Расходы: {s['expense']} | Баланс: {s['balance']}")
            elif choice == "4" and user.role == "admin":
                CategoryRepository.create(input("Название: "), input("Тип (income/expense): ").strip(), float(input("Лимит: ")))
                print("Категория создана.")
            elif choice == "5" and user.role == "admin":
                export_all_formats()
                print("Экспорт выполнен в out/")
            elif choice == "0":
                break
        except Exception as e:
            print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()
