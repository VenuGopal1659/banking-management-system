
from db_setup import get_connection
from validators import validate_withdraw_amount
from audit import log_audit


def withdraw():
    account_no = input("Enter Account Number: ")
    amount = float(input("Enter Withdraw Amount: "))

    conn = get_connection()

    if conn is None:
        print("Database connection failed.")
        return

    cursor = conn.cursor()

    # Check account exists
    cursor.execute(
        "SELECT balance FROM accounts WHERE account_no = %s",
        (account_no,)
    )
    result = cursor.fetchone()

    if result is None:
        print("Account not found.")
        cursor.close()
        conn.close()
        return

    current_balance = result[0]

    # Validation
    daily_limit = 50000

    result_msg = validate_withdraw_amount(
        amount,
        current_balance,
        daily_limit
    )

    if result_msg != "withdraw successfully":
        print(result_msg)
        cursor.close()
        conn.close()
        return

    # Maintain minimum balance
    min_balance = 500

    if (current_balance - amount) < min_balance:
        print(
            f"Withdrawal denied. Minimum balance of ₹{min_balance} must be maintained."
        )
        cursor.close()
        conn.close()
        return

    # Update balance
    new_balance = current_balance - amount

    cursor.execute(
        """
        UPDATE accounts
        SET balance = %s
        WHERE account_no = %s
        """,
        (new_balance, account_no)
    )

    # Transaction record
    cursor.execute(
        """
        INSERT INTO transactions
        (account_no, transaction_type, amount)
        VALUES (%s, %s, %s)
        """,
        (account_no, "Withdraw", amount)
    )

    conn.commit()

    # Audit log
    log_audit(account_no, "Withdraw Success")

    print("\nWithdraw Successful")
    print("Remaining Balance:", new_balance)

    cursor.close()
    conn.close()


if __name__ == "__main__":
    withdraw()