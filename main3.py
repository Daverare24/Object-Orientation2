#enumerate

class myclass:
    def pairofelements(self, tuple1,target):
        lookup = {}
        sum = 0
        for i,value in enumerate(tuple1):
            sum = sum+ value
            if sum <= target:
                lookup[i] = sum
            else:
                break


        print("The index number of target", i-1)
        print(lookup)

obj1 = myclass()
tuple1 = {10,20,30,40,50,60,70}
obj1.pairofelements(tuple1,100)