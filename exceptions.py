

class invalidnameError(Exception):
    pass
def validate_name(name):
    if not name.isalpha():
        raise invalidnameError("name must contain alphabets only")
    

try:
    validate_name("venu123")
    
except invalidnameError as e:
    print(e)





class invalidpinerror(Exception):
    pass
def validate_pin(pin):
    if len(pin) !=4:
        raise invalidpinerror("pin must exactly 4 digits")
try:
    validate_pin("12")
except invalidpinerror as e:
    print(e)



class insufficentfundserror(Exception):
    pass
def withdraw(amount,balance):
    if amount>balance:
        raise insufficentfundserror("insufficientbalance")
    
try:
    withdraw(5000,2000)
except insufficentfundserror as e:
    print(e)








































