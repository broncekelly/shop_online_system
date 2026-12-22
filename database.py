import sqlite3

conn = sqlite3.connect("online_shop.db")
cursor = conn.cursor()

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        description TEXT NOT NULL,
        price REAL NOT NULL,
        stock INTEGER NOT NULL
    )
    """
)
cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS orders(
    id  INTEGER  PRIMARY KEY AUTOINCREMENT,
    NAME TEXT NOT NULL,
    EMAIL  TEXT NOT  NULL UNIQUE,
    PASSWORD TEXT NOT NULL
    
    )
    """
)
cursor.execute(
    """
    CREATE  TABLE IF NOT EXISTS category(
    category_id INTEGER PRIMARY KEY ,
    category_name TEXT NOT NULL

    )
    """
)
cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS payment(
    id INTEGER PRIMARY KEY,
    order_id  INTEGER,
    payment_method TEXT NOT NULL

    )
    """
)
cursor.execute("""
CREATE TABLE IF NOT EXISTS cart (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    FOREIGN KEY (product_id) REFERENCES products(id)
)
""")



conn.commit()
conn.close()