

from account import Account
from withdraw import withdraw
from balance import check_balance
from history import get_history
from deposit import validate_deposit_amount
while True:
    print("\n=====  BANKING MANAGEMENT SYSTEM =====")
    print("1.Create Account")
    print("2.Deposit")
    print("4.withdraw")
    print("3.Check Balance")
    print("4.Transaction History")
    print("5.Exit")

    choice = input("Enter Choice: ")

    if choice=="1":
        acc = Account()
        acc.create_account()

    elif choice=="2":
        pass
    elif choice=="3":
        withdraw()

    elif choice=="4":
        check_balance()

    elif choice=="5":
        account_no = input("Enter Account Number: ")
        get_history(account_no)

    elif choice=="6":
        print("Thank you for using Banking Managemnent system")
        break
    else:
        print("Invalid choice! plese try again.")