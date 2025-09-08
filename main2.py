#constructor and destructor

class myclass:
    def __init__(self):
        print("constructor is called")
    def __del__(self):
        print("Destructor is called")

obj1 =  myclass()
del(obj1)
print("this is the middle of the program")