import sqlite3

def connect():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    # Users Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    # Donors Table 
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS donors(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age TEXT,
        gender TEXT,
        blood_group TEXT,
        phone TEXT
    )
    """)

    # Blood Stock Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS blood_stock(
        blood_group TEXT PRIMARY KEY,
        liters REAL
    )
    """)

    # Requests Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS requests(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_name TEXT,
        blood_group TEXT,
        liters REAL,
        status TEXT,
        date TEXT
    )
    """)

    # Insert default blood groups if the stock table is empty
    cursor.execute("SELECT COUNT(*) FROM blood_stock")
    if cursor.fetchone()[0] == 0:
        groups = ['A+', 'B+', 'O+', 'AB+', 'A-', 'B-', 'O-', 'AB-']
        for g in groups:
            default_val = 0.45 if g in ['O+', 'AB+', 'B-'] else 0.0
            cursor.execute("INSERT INTO blood_stock (blood_group, liters) VALUES (?, ?)", (g, default_val))

    conn.commit()
    conn.close()

connect()
