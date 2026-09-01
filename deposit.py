from db_setup import get_connection
from validators import validate_deposit_amount
from audit import log_audit

def deposit():
    account_no = input("Enter Account Number: ")
    amount = float(input("Enter Deposit Amount: "))

    conn = get_connection()

    if conn is None:
        print("Database connection failed.")
        return
    cursor=conn.cursor

    cursor.excute(
     "select balance from accounts where account_no=%s",
     (account_no)
    )
    result=cursor.fetchone()
    if result is None:
        print("Account not found")
        cursor.close()
        conn.close()
        return
    current_balance=float(result[0])
    msg=validate_deposit_amount(amount)
    if msg!="deposited success fully":
        print(msg)
        cursor.close()
        conn.close()
        return
    new_balance=current_balance+amount
    cursor.execute(
        """
        update accounts
        set balance=%s
        where account_no=%s
        """,
        (new_balance,account_no)
    )

    cursor.excute(
        """
        insert into transactions
        (account_no,transaction_type,amount)
        values(%s,%s,%s)
        """
    )
    conn.commit()
    log_audit(account_no,"Deposit success")
    print("\nDeposit successful")
    print("Update Balance:",new_balance)
    cursor.close()
    conn.close()
if __name__=="__main__":
    deposit()





















