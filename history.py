

import mysql.connector
from config import DB_CONFIG

def get_history(account_no):

    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM transactions
        WHERE account_no = %s
        ORDER BY transaction_time DESC
    """, (account_no,))

    data = cursor.fetchall()

    for row in data:
        print(row)

    cursor.close()
    conn.close()


if __name__ == "__main__":
    account_no = input("Enter Account Number: ")
    get_history(account_no)





































