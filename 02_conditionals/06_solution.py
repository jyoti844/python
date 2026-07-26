distance = int(input("Fill the distance : "))


if distance < 3:
    transport = ("walk")
elif distance <= 15:
    transport = ("By Bike")
else:
     transport = ("By Car")
print("AI recommends you the transport of : ", transport)