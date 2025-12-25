def check_strong_password():
    if (any(char.isdigit() for char in password) and
        any(char.isupper() for char in password) and
        any(char.islower() for char in password) and
        any (char in "!@#$%^&*()-+" for char in password)):
        print("The password", password ,"is strong")
    elif (any(char.isdigit() for char in password) and
        any(char.isupper() for char in password) and
        any(char.islower() for char in password)):
        print("The password", password, "is moderate")
    else:
        print("The password", password, "is weak")

def check_moderate_password():
    if (any(char.isdigit() for char in password) and
        any(char.isupper() for char in password) and
        any(char.islower() for char in password) and
        any(char in "!@#$%^&*()-+" for char in password)):
        print("The password", password, "is moderate")
    elif (any(char.isdigit() for char in password) and
        any(char.isupper() for char in password) and
        any(char.islower() for char in password)):
        print("The password", password, "is moderate")
    else:
        print("The password", password, "is weak")


print("WELCOME TO PASSWORD CHECKER")
password=input("enter the pasword : ")
if len(password)>=8:
    check_strong_password()
elif 8>len(password)>=6:
    check_moderate_password()
else:
    print("The password", password, "is weak")
    