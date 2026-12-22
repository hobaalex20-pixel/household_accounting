from dataclasses import dataclass

@dataclass
class User:
    user_id: int
    name: str
    login: str
    password: str
    role: str

@dataclass
class Category:
    category_id: int
    name: str
    type: str
    budget_limit: float

@dataclass
class Transaction:
    transaction_id: int
    user_id: int
    category_id: int
    amount: float
    description: str
    created_at: str
    category_name: str | None = None
    category_type: str | None = None
    user_name: str | None = None
