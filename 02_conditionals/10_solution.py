species = input("Enter the type of pet : ")

pet_year  = int(input("Enter your pet year "))

if species == "Dog":
    if pet_year < 2:
        print("puppy food")
    else:
        print("dog food")
else:
    if pet_year <= 5:
        print("cat food")
    else :
        print("senior cat food")