n = int(input("Give the numbers series : "))

sum_even = 0

for i in range(1,n+1):
    if i%2 == 0:
        sum_even+1

print("sum of even number : ", sum_even)