"""Core: SQLite access (Singleton pattern) + schema + seed data."""
import os
import sqlite3

from werkzeug.security import generate_password_hash

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INSTANCE_DIR = os.path.join(BASE_DIR, "instance")
DB_PATH = os.path.join(INSTANCE_DIR, "online_medicine.db")


class DatabaseConnection:
    """Singleton Pattern: one shared SQLite connection factory."""
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def get_connection(self):
        os.makedirs(INSTANCE_DIR, exist_ok=True)
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        return conn


db_conn = DatabaseConnection()


def init_db():
    conn = db_conn.get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'Customer',
            allergies TEXT DEFAULT '',
            is_active INTEGER DEFAULT 1
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS roles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            permissions TEXT NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS medicines (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            active_ingredient TEXT DEFAULT '',
            price REAL NOT NULL,
            stock INTEGER NOT NULL DEFAULT 0,
            status TEXT NOT NULL DEFAULT 'In stock',
            requires_prescription INTEGER DEFAULT 0
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_code TEXT UNIQUE NOT NULL,
            user_id INTEGER,
            customer_name TEXT NOT NULL,
            recipient_name TEXT,
            address TEXT,
            city TEXT,
            phone TEXT,
            payment_method TEXT DEFAULT 'Credit card',
            total_amount REAL NOT NULL,
            status TEXT NOT NULL DEFAULT 'Preparing',
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS prescriptions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            filename TEXT NOT NULL,
            detected_items TEXT NOT NULL,
            allergy_conflict INTEGER DEFAULT 0,
            status TEXT NOT NULL DEFAULT 'Under review',
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)

    _seed(cursor)
    conn.commit()
    conn.close()


def _seed(cursor):
    # Default roles
    for r_name, perms in [
        ("Customer", "Shop, upload, track"),
        ("Pharmacist", "Review, update availability"),
        ("Admin", "Manage system"),
    ]:
        cursor.execute("INSERT OR IGNORE INTO roles (name, permissions) VALUES (?, ?)", (r_name, perms))

    # Demo accounts
    demo_users = [
        ("System Admin", "admin@pharmacy.com", "01000000000", "Admin@123", "Admin", ""),
        ("Pharmacist A", "pharmacist@example.com", "01011111111", "Pharma@123", "Pharmacist", ""),
        ("Customer A", "customer@example.com", "01022222222", "User@123", "Customer", "Penicillin"),
    ]
    for full_name, email, phone, pwd, role, allergies in demo_users:
        cursor.execute("SELECT id FROM users WHERE email = ?", (email,))
        if not cursor.fetchone():
            cursor.execute(
                "INSERT INTO users (full_name, email, phone, password_hash, role, allergies) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (full_name, email, phone, generate_password_hash(pwd), role, allergies),
            )

    # Sample medicines
    sample_meds = [
        ("Paracetamol 500 mg", "Paracetamol", 25.0, 120, "In stock", 0),
        ("Vitamin C 1000 mg", "Ascorbic acid", 90.0, 40, "In stock", 0),
        ("Amoxicillin 500 mg", "Amoxicillin,Penicillin", 65.0, 50, "In stock", 1),
        ("Brand X", "Amoxicillin,Penicillin", 80.0, 0, "Out of stock", 1),
        ("Brand Y", "Azithromycin", 75.0, 30, "In stock", 1),
        ("Ibuprofen 400 mg", "Ibuprofen", 35.0, 60, "In stock", 0),
        ("Cetirizine 10 mg", "Cetirizine", 30.0, 45, "In stock", 0),
        ("Omeprazole 20 mg", "Omeprazole", 55.0, 35, "In stock", 0),
        ("Metformin 500 mg", "Metformin", 40.0, 80, "In stock", 1),
    ]
    for med in sample_meds:
        cursor.execute(
            "INSERT OR IGNORE INTO medicines "
            "(name, active_ingredient, price, stock, status, requires_prescription) "
            "VALUES (?, ?, ?, ?, ?, ?)", med)

    # Sample orders
    sample_orders = [
        ("OM-1001", None, "Customer A", "Customer A", "Cairo", "Cairo", "01022222222", "Credit card", 165.0, "Preparing"),
        ("OM-1002", None, "Customer B", "Customer B", "Giza", "Giza", "01033333333", "Cash", 50.0, "Out for delivery"),
        ("OM-1003", None, "Customer C", "Customer C", "Nasr City", "Cairo", "01044444444", "Credit card", 115.0, "Delivered"),
    ]
    for order in sample_orders:
        cursor.execute(
            "INSERT OR IGNORE INTO orders "
            "(order_code, user_id, customer_name, recipient_name, address, city, phone, payment_method, total_amount, status) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", order)
