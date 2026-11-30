import sqlite3
from pathlib import Path

# Путь к файлу базы данных
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "flower_shop.db"

def get_connection():
    """Создаёт подключение к базе данных."""
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

def create_tables():
    """Создаёт таблицы базы данных."""

    connection = get_connection()
    cursor = connection.cursor()

    # Пользователи
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            login TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    """)

    # Категории цветов
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
    """)

    # Поставщики
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS suppliers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT,
            email TEXT,
            address TEXT
        )
    """)

    # Товары
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category_id INTEGER,
            color TEXT,
            price REAL NOT NULL,
            quantity INTEGER NOT NULL DEFAULT 0,
            supplier_id INTEGER,
            description TEXT,

            FOREIGN KEY (category_id)
                REFERENCES categories(id)
                ON DELETE SET NULL,

            FOREIGN KEY (supplier_id)
                REFERENCES suppliers(id)
                ON DELETE SET NULL
        )
    """)

    # Клиенты
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS clients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            phone TEXT,
            email TEXT,
            address TEXT
        )
    """)

    # Сотрудники
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            position TEXT NOT NULL,
            phone TEXT,
            email TEXT
        )
    """)

    # Заказы
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_id INTEGER,
            employee_id INTEGER,
            order_date TEXT NOT NULL,
            total_price REAL NOT NULL DEFAULT 0,
            status TEXT NOT NULL,

            FOREIGN KEY (client_id)
                REFERENCES clients(id)
                ON DELETE SET NULL,

            FOREIGN KEY (employee_id)
                REFERENCES employees(id)
                ON DELETE SET NULL
        )
    """)

    # Товары в заказах
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL,

            FOREIGN KEY (order_id)
                REFERENCES orders(id)
                ON DELETE CASCADE,

            FOREIGN KEY (product_id)
                REFERENCES products(id)
                ON DELETE RESTRICT
        )
    """)

    connection.commit()
    connection.close()

def add_default_data():
    """Добавляет начальные данные в базу."""

    connection = get_connection()
    cursor = connection.cursor()

    # Пользователь для входа
    cursor.execute("""
        INSERT OR IGNORE INTO users (login, password, role)
        VALUES (?, ?, ?)
    """, ("admin", "admin", "Администратор"))

    # Категории цветов
    categories = [
        "Розы",
        "Тюльпаны",
        "Пионы",
        "Лилии",
        "Букеты",
        "Комнатные растения",
        "Подарочные наборы"
    ]

    for category in categories:
        cursor.execute("""
            INSERT OR IGNORE INTO categories (name)
            VALUES (?)
        """, (category,))

    # Поставщики
    suppliers = [
        (
            "ООО «Флора»",
            "+7 900 111-11-11",
            "flora@mail.ru",
            "Москва"
        ),
        (
            "ИП Иванов",
            "+7 900 222-22-22",
            "ivanov@mail.ru",
            "Санкт-Петербург"
        )
    ]

    for supplier in suppliers:
        cursor.execute("""
            INSERT INTO suppliers (name, phone, email, address)
            SELECT ?, ?, ?, ?
            WHERE NOT EXISTS (
                SELECT 1
                FROM suppliers
                WHERE name = ?
            )
        """, (*supplier, supplier[0]))

    # Получаем категории
    cursor.execute("SELECT id, name FROM categories")

    category_map = {
        row["name"]: row["id"]
        for row in cursor.fetchall()
    }

    # Получаем поставщиков
    cursor.execute("SELECT id, name FROM suppliers")

    supplier_map = {
        row["name"]: row["id"]
        for row in cursor.fetchall()
    }

    # Начальные товары
    products = [
        (
            "Роза Эквадор",
            category_map["Розы"],
            "Красный",
            350,
            25,
            supplier_map["ООО «Флора»"],
            "Крупная красная роза"
        ),
        (
            "Роза Акито",
            category_map["Розы"],
            "Белый",
            400,
            18,
            supplier_map["ООО «Флора»"],
            "Белая роза"
        ),
        (
            "Тюльпан",
            category_map["Тюльпаны"],
            "Жёлтый",
            180,
            43,
            supplier_map["ИП Иванов"],
            "Свежий весенний тюльпан"
        ),
        (
            "Пион",
            category_map["Пионы"],
            "Розовый",
            450,
            12,
            supplier_map["ИП Иванов"],
            "Ароматный розовый пион"
        )
    ]

    for product in products:
        cursor.execute("""
            INSERT INTO products
            (
                name,
                category_id,
                color,
                price,
                quantity,
                supplier_id,
                description
            )
            SELECT ?, ?, ?, ?, ?, ?, ?
            WHERE NOT EXISTS (
                SELECT 1
                FROM products
                WHERE name = ?
            )
        """, (*product, product[0]))

    connection.commit()
    connection.close()

if __name__ == "__main__":
    create_tables()
    add_default_data()

    print("База данных успешно создана!")
