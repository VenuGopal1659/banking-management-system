from db_setup import get_connection
from validators import hash_pin

def login():

    account_no = input("Enter Account Number: ")
    pin = input("Enter 4-digit PIN: ")

    conn = get_connection()

    if conn is None:
        print("Database connection failed.")
        return None

    cursor = conn.cursor()

    
    cursor.execute("""
        SELECT holder_name, pin_hash, failed_attempts, status
        FROM accounts
        WHERE account_no=%s
    """, (account_no,))

    result = cursor.fetchone()

    if result is None:
        print("Account not found.")
        cursor.close()
        conn.close()
        return None

    holder_name, stored_pin, failed_attempts, status = result

    if status == "LOCKED":
        print("Your account is locked.")
        cursor.close()
        conn.close()
        return None

    if stored_pin == hash_pin(pin):

        cursor.execute("""
            UPDATE accounts
            SET failed_attempts = 0
            WHERE account_no=%s
        """, (account_no,))

        conn.commit()

        print(f"Welcome {holder_name}")

        cursor.close()
        conn.close()

        return account_no

    failed_attempts += 1

    if failed_attempts >= 3:

        cursor.execute("""
            UPDATE accounts
            SET failed_attempts=%s,
                status='LOCKED'
            WHERE account_no=%s
        """, (failed_attempts, account_no))

        print("Account Locked after 3 incorrect PIN attempts.")

    else:

        cursor.execute("""
            UPDATE accounts
            SET failed_attempts=%s
            WHERE account_no=%s
        """, (failed_attempts, account_no))

        print(f"Wrong PIN. Attempts left: {3-failed_attempts}")

    conn.commit()

    cursor.close()
    conn.close()

    return None


if __name__ == "__main__":
    login()































