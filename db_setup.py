import mysql.connector
from config import DB_CONFIG

def get_connection():
    try:
        conn = mysql.connector.connect(
            host=DB_CONFIG["host"],
            user=DB_CONFIG["user"],
            password=DB_CONFIG["password"],
            database=DB_CONFIG["database"]
        )
        if conn.is_connected():
            return conn
    except Exception as e:
        print("Connection Error:", e)
        return None

try:
    init_conn = mysql.connector.connect(
        host=DB_CONFIG["host"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"]
    )
    init_cursor = init_conn.cursor()
    init_cursor.execute("CREATE DATABASE IF NOT EXISTS banking_db")
    init_cursor.close()
    init_conn.close()
except Exception as e:
    print("DB Creation Error:", e)


conn = None
cursor = None
try:
    conn = get_connection()
    if conn is None:
        print("Failed to connect to database.")
    else:
        cursor = conn.cursor()

        cursor.execute("""
    CREATE TABLE IF NOT EXISTS accounts (
    account_no VARCHAR(20) PRIMARY KEY,
    holder_name VARCHAR(100) NOT NULL,
    pin_hash VARCHAR(255) NOT NULL,
    balance DECIMAL(15, 2) DEFAULT 0.00,
    account_type ENUM('SAVINGS', 'CURRENT') NOT NULL,
    status VARCHAR(20) DEFAULT 'ACTIVE',
    failed_attempts INT DEFAULT 0
    )""")

        cursor.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
    transaction_id INT AUTO_INCREMENT PRIMARY KEY,
    account_no VARCHAR(20),
    transaction_type VARCHAR(30),
    amount DECIMAL(15, 2),
    transaction_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (account_no) REFERENCES accounts(account_no)
    )""")

        cursor.execute("""
    CREATE TABLE IF NOT EXISTS audit_log (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    account_no VARCHAR(20),
    activity VARCHAR(100),
    log_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )""")

        cursor.execute("""
    CREATE TABLE IF NOT EXISTS daily_withdrawal_limit (
    account_no VARCHAR(20) PRIMARY KEY,
    withdrawal_date DATE,
    total_withdrawn DECIMAL(15, 2) DEFAULT 0.00,
    FOREIGN KEY (account_no) REFERENCES accounts(account_no)
    )""")

        conn.commit()
        print("All tables created successfully.")

except Exception as ex:
    print("Error:", ex)
finally:
    if conn and conn.is_connected():
        cursor.close()
        conn.close()