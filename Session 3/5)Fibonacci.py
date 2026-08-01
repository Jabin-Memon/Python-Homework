# 5) Display the Fibonacci series up to N terms (N = user input)

print("*"*25, "Fibonacci Series Generator", "*"*25)
first = 0
second = 1
count = 2
N = int(input("Enter the number of Fibonacci terms: "))


while N<=0:
   print("Error: ***** Number should be greater than 0 ***** :Error") 
   N = int(input("Enter the number of Fibonacci terms: "))


if N == 1:
    print(first)

else:
    print (first)
    print (second)
    while count < N:
        next = first + second
        first = second
        second = next
        print(next)
        count = count+1

