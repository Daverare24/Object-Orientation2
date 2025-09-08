#method convert to uppercase

class iostring:
    def __init__(self ):
        self.str1 = ()

    def getstr(self):
        self.str1 = input("Enter The String: ")
    
    def putstr(self):
        print("The upper case of the string is", self.str1.upper())

obj1 = iostring()
obj1.getstr()
obj1.putstr()
