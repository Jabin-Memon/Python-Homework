# 6) Password Validator: Check if a password entered by the user meets these conditions:
# > At least 8 characters
# > Contains both uppercase and lowercase letters
# > Contains at least one number


password = input("Enter Password: ")

while len(password) < 8:
    print("Password should be atleast 8 characters long")
    password = input("Enter Password: ")

uppercase_found = False
lowercase_found = False
number_found = False

for:
if password.isupper():
    print("password should contain one upercase letter")
    password = input("Enter Password: ")
    uppercase_found = True

elif password.islower():
    print("password should contain one lowercase letter")
    password = input("Enter Password: ")
    lowercase_found = True


elif password.isdigit():
    print("password should contain one number")
    password = input("Enter Password: ")
    number_found = True

else:
    print("Password accepted")
    