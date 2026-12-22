from datetime import date
from repositories.repositories import UserRepository, CategoryRepository, TransactionRepository

class AuthService:
    @staticmethod
    def login(login: str, password: str):
        user = UserRepository.get_by_login(login.strip())
        if not user or user.password != password:
            raise ValueError("Неверный логин или пароль.")
        return user

    @staticmethod
    def register(name: str, login: str, password: str):
        if not name.strip() or not login.strip() or not password.strip():
            raise ValueError("Все поля должны быть заполнены.")
        if UserRepository.get_by_login(login.strip()):
            raise ValueError("Пользователь с таким логином уже существует.")
        UserRepository.create(name.strip(), login.strip(), password, "user")

class HouseholdService:
    @staticmethod
    def add_transaction(user_id: int, category_id: int, amount: float, description: str):
        if amount <= 0:
            raise ValueError("Сумма должна быть больше нуля.")
        if not CategoryRepository.get_by_id(category_id):
            raise ValueError("Указанная категория не найдена.")
        TransactionRepository.create(user_id, category_id, amount, description.strip(), str(date.today()))

    @staticmethod
    def get_summary() -> dict:
        txs = TransactionRepository.get_all_detailed()
        income = sum(t.amount for t in txs if t.category_type == "income")
        expense = sum(t.amount for t in txs if t.category_type == "expense")
        return {"income": income, "expense": expense, "balance": income - expense}
