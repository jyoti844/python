username = "chaiaurcode"

def func():
    username = "chai"
    print(username)



print(username)
func()





#clouser/ factory function

def chaicode(num):
    def actual(x):
        return x ** num
    return actual
f = chaicode(2)
g = chaicode(3)
print(f) #reference of actual function
print(f(3)) #9