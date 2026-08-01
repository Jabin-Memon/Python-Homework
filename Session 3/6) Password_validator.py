# 6) Password Validator: Check if a password entered by the user meets these conditions:
# > At least 8 characters
# > Contains both uppercase and lowercase letters
# > Contains at least one number


print("*" * 20, "Password Validator", "*" * 20)

while True:

    password = input("Enter Password: ")

    if len(password) < 8:
        print("Password should be at least 8 characters long.")
        continue

    uppercase_found = False
    lowercase_found = False
    number_found = False

    for character in password:

        if character.isupper():
            uppercase_found = True

        elif character.islower():
            lowercase_found = True

        elif character.isdigit():
            number_found = True

    if uppercase_found and lowercase_found and number_found:
        print("Password accepted.")
        break

    if not uppercase_found:
        print("Password should contain at least one uppercase letter.")

    if not lowercase_found:
        print("Password should contain at least one lowercase letter.")

    if not number_found:
        print("Password should contain at least one number.")









