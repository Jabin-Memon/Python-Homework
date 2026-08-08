# Question 3 – Monthly Electricity Bill Calculator

print("💡"*6, "⚡"*6, "~~~ Electricity Bill Calculator ~~~", "⚡"*6, "💡"*6)

units = float(input("Enter units consumed: "))
tvs = int(input("Enter number of televisions: "))



if units <= 100:
    rate = 9.43

elif units <= 200:
    rate = 10.29

elif units <= 300:
    rate = 12.43

elif units <= 400:
    rate = 14.43

elif units <= 500:
    rate = 16.43

elif units <= 600:
    rate = 18.43

elif units <= 700:
    rate = 20.43

else:
    rate = 22.43


electricity_charges = units * rate

electricity_duty = (1.5*electricity_charges)/100

tv_fees = tvs*35

fuel_cost = units*3.7

pre_tax = electricity_charges + electricity_duty + tv_fees + fuel_cost

if pre_tax > 25000:
    sales_tax = (pre_tax*7.5)/100

else:
   sales_tax = 0


total_bill = pre_tax + sales_tax

print ("Electricity charges: ", electricity_charges)
print ("Duty: ", electricity_duty)
print ("TV Fees: ", tv_fees)
print ("Fuel Cost: ", fuel_cost)

if sales_tax >0:
    print ("Sales Tax: ", sales_tax)

print ("Total Final Bill: ", total_bill)
