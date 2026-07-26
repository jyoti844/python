def sum_All(*args): #multipple argument 
    print(args)  # tuple dega
    print(*args) # number dega
    return sum(args)


print(sum_All(1, 2, 3 ))
print(sum_All(1, 2, 3 ,5))
print(sum_All(1, 2, 3 ,5, 6))