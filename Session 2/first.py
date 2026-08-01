# Write a Python program that prompts the user to enter their name and age. Then, print a message greeting the user and informing them of their age in 10 years. Ensure that the output message is formatted as follows: "Hello, [name]! In 10 years, you will be [age_in_10_years] years old." (e.g., "Hello, John! In 10 years, you will be 35 years old.")

name = input("Enter your name:")
age = int(input ("Enter your age:"))

print ("Hello", name +"!","in 10 years, you will be", (age + 10), "years old" )



# 1) Make list of numbers having element multiple of 5 
num = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
print (num)

# 2) Remove the 3 and 4 element containg in the list
del num [3]
# remove the 4th element
del num [2] 
# remove the 3rd element
print (num)

# 3) Remove the second last element
del num [-2]
# remove the second last element
print (num)

# 4) Replace 35 with 37 
num[4] = 37
print(num)

# 5) Add 45.5 after 45
num.insert(6, 45.5)
print(num)

# 6) write "Multiples of 5" at the end of list
num = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
num.append("Multiples of 5")
print(num)

# 7) write your name at the 6th index of list
num.insert(6, "Jabin")
print(num)

