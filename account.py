from validators import *
from db_setup import get_connection
from audit import log_audit
import random


class Account:
    def __init__(self):
        self.holder_name = input("Enter name: ")
        self.pin = input("Enter 4-digit PIN: ")
        self.account_type = input("Enter account type (Savings/Current): ")
        self.account_no = None
        self.balance = float(input("Enter balance: "))

    def generate_account_no(self):
        return str(random.randint(100000000000, 999999999999))

    def create_account(self):

        # Validate name
        name_result = validate_holder_name(self.holder_name)
        print(name_result)

        # Validate PIN
        pin_result = valid_pin(self.pin)
        print(pin_result)

        if "valid" not in pin_result.lower():
            print("Account creation failed.")
            return

        self.account_no = self.generate_account_no()

        conn = get_connection()

        if conn is None:
            print("Database connection failed.")
            return

        cursor = conn.cursor()

        query = """
        INSERT INTO accounts
        (account_no, holder_name, pin_hash, balance, account_type, status)
        VALUES (%s, %s, %s, %s, %s, 'Active')
        """

        values = (
        self.account_no,
        self.holder_name,
        hash_pin(self.pin),
        self.balance,
        self.account_type
)

        cursor.execute(query, values)
        conn.commit()

        log_audit(self.account_no, "Account Created")

        print("\nAccount Created Successfully!")
        print("Account Number:", self.account_no)

        cursor.close()
        conn.close()


if __name__ == "__main__":
    acc = Account()
    acc.create_account()

































































    



























