


from db_setup import get_connection

def check_balance():
    account_no = input("Enter Account Number: ")
    conn = get_connection()
    cursor = conn.cursor()

    query = """Select balance from accounts where account_no = %s"""
    cursor.execute(query,(account_no,))

    result = cursor.fetchone()

    if result is None:
        print("Account not found")
        return
    balance = result[0]

    print("Current Balance: ",balance)

    cursor.close()
    conn.close()

if __name__ == "__main__":
    check_balance()























# import random as r
# balance=5000
# class Check_balance:
#     blance=5000
#     @staticmethod
#     def check_balance(account_no):

#         digit='1234567890'

#         genarate_acc='acc'
    
#         for i in range (10):
#             genarate_acc+=r.choice(digit)
#         print(genarate_acc)

#         if len(account_no)==13 and account_no.startswith("acc"):
#             return "account number is formate of acc2025645789"
#         else:
#              return"account number is invalid or incorrect"
#     @staticmethod
#     def validate_name(name):
#         if not name:
#             return "name should not cantains empty sapce"

#         if name.isalpha():
#             return  f"{name}  name is valid"
#         else:
#             return"always starts with alphabets only"
#     @staticmethod
#     def validate_pin(pin):
#         if not pin:
#             return "enter the pin "   

#         if pin=="1111" or pin=="1234":
#                 return "weak passwors"
#         if len(pin)==4:
#             return ("validpin")
#         else:
#             return "contains pin= 4 digits and numbers only "
        
#     @staticmethod
#     def show_balance():
#         return f"your avalable balnce is {Check_balance.blance}"
        
# account_no=input("enter the account number")
# name=input("enetr the name")
# pin=input("enter the pin")
# c=Check_balance.check_balance(account_no)
# v=Check_balance.validate_name(name)
# x=Check_balance.validate_pin(pin)
# y=Check_balance.show_balance()
    
# print(c)
# print(v)
# print(x)
# print(y)









































