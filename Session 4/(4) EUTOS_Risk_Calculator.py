# Question 4: EUTOS Risk Calculator

print("!"*25, "***EUTOS Risk Calculator***", "!"*25)



while True:
    basophil = int(input("Insert Basophil Percentage: "))

    if 0 <= basophil <= 25:
        break
    else:
        print("Invalid input! Value should be between 0 and 25.")

while True:
    spleen = int(input("Insert Spleen Size: "))

    if 0 <= spleen <= 40:
        break
    else:
        print("Invalid input! Value should be between 0 and 40.")


def EUTOS(a, b):
    score = (7 * a) + (4 * b)
    return score


score = EUTOS(basophil, spleen)

print("EUTOS Score:", score)

if score  > 87:
    print('"High Risk"')

else:
    print('"Low Risk"')




