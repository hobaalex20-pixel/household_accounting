from database.database import get_connection
from models.entities import User, Category, Transaction

class UserRepository:
    @staticmethod
    def get_by_login(login: str) -> User | None:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT user_id, name, login, password, role FROM users WHERE login = ?", (login,))
        row = cur.fetchone()
        conn.close()
        return User(*row) if row else None

    @staticmethod
    def create(name: str, login: str, password: str, role: str = "user"):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO users (name, login, password, role) VALUES (?, ?, ?, ?)",
                    (name, login, password, role))
        conn.commit()
        conn.close()

class CategoryRepository:
    @staticmethod
    def get_all() -> list[Category]:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT category_id, name, type, budget_limit FROM categories")
        rows = cur.fetchall()
        conn.close()
        return [Category(*r) for r in rows]

    @staticmethod
    def get_by_id(category_id: int) -> Category | None:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT category_id, name, type, budget_limit FROM categories WHERE category_id = ?", (category_id,))
        row = cur.fetchone()
        conn.close()
        return Category(*row) if row else None

    @staticmethod
    def create(name: str, cat_type: str, budget_limit: float):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO categories (name, type, budget_limit) VALUES (?, ?, ?)",
                    (name, cat_type, budget_limit))
        conn.commit()
        conn.close()

class TransactionRepository:
    @staticmethod
    def create(user_id: int, category_id: int, amount: float, description: str, created_at: str):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO transactions (user_id, category_id, amount, description, created_at)
            VALUES (?, ?, ?, ?, ?)
        """, (user_id, category_id, amount, description, created_at))
        conn.commit()
        conn.close()

    @staticmethod
    def get_all_detailed() -> list[Transaction]:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT t.transaction_id, t.user_id, t.category_id, t.amount, t.description, t.created_at,
                   c.name, c.type, u.name
            FROM transactions t
            JOIN categories c ON t.category_id = c.category_id
            JOIN users u ON t.user_id = u.user_id
            ORDER BY t.created_at DESC
        """)
        rows = cur.fetchall()
        conn.close()
        return [Transaction(*r) for r in rows]
