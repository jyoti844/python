age =  int(input("Provide me an age : "))
day = input("Enter today weekday pls : ")

price = 12 if age >= 18 else 8

if day == "Wednesday":
    price = price - 2
print("Tickect price for you is $", price)