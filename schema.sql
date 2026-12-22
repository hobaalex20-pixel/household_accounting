DROP TABLE IF EXISTS transactions;
DROP TABLE IF EXISTS categories;
DROP TABLE IF EXISTS users;

CREATE TABLE users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    login TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    role TEXT NOT NULL CHECK(role IN ('admin', 'user'))
);

CREATE TABLE categories (
    category_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    type TEXT NOT NULL CHECK(type IN ('income', 'expense')),
    budget_limit REAL DEFAULT 0.0
);

CREATE TABLE transactions (
    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    category_id INTEGER NOT NULL,
    amount REAL NOT NULL CHECK(amount > 0),
    description TEXT,
    created_at TEXT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users (user_id),
    FOREIGN KEY (category_id) REFERENCES categories (category_id)
);

INSERT INTO users (name, login, password, role) VALUES
('Глава семьи', 'admin', 'admin123', 'admin'),
('Член семьи', 'user1', 'user123', 'user');

INSERT INTO categories (name, type, budget_limit) VALUES
('Зарплата', 'income', 60000),
('Продукты питания', 'expense', 20000),
('Коммунальные услуги', 'expense', 5000),
('Транспорт', 'expense', 4000),
('Одежда и обувь', 'expense', 5000),
('Образование', 'expense', 3000),
('Медицина', 'expense', 2000),
('Развлечения и отдых', 'expense', 3000),
('Сбережения', 'expense', 14000);

INSERT INTO transactions (user_id, category_id, amount, description, created_at) VALUES
(1, 1, 60000, 'Месячная зарплата', '2026-12-01'),
(2, 2, 500, 'Покупка продуктов', '2026-12-01'),
(2, 4, 100, 'Проезд', '2026-12-02'),
(1, 3, 5000, 'Оплата ЖКХ', '2026-12-05'),
(1, 9, 14000, 'Перевод в резерв', '2026-12-10');
