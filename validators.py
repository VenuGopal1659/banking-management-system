



def validate_holder_name(name):
    if not name:
        return "name should not cantains empty sapce"

    if name.isalpha():
        return  f"{name}  name is valid"
    else:
        return"always starts with alphabets only"
    

def valid_pin(pin):
    if not pin:
        return ("enter the pin")
    if not pin.isdigit():
         return "enter the pin only digits"
    if pin in ["1111","1234"]:
            return "weak passwors"
    if len(pin)!=4:
            return "pin must be exactly 4 digits"
    return "valid pin"


import hashlib

def hash_pin(pin):
    hashed_pin=hashlib.sha256(pin.encode()).hexdigest()
    return hashed_pin




def validate_deposit_amount(amount):


    if amount<100:
        return "minimum amount is 100 only"
        
    if amount>100000:
        return "maximum amount is 100000"
    return "deposited success fully"




def validate_withdraw_amount(amount,balance,daily_limit):
    if amount<100:
        return "minimum amount is 100"
    if balance<amount:
        return "insufficient balance"
    if balance-amount<500:
        return "maintain minimum balance"
    if amount>daily_limit:
        return"daily limit exeeded"
    return "withdraw successfully"
























