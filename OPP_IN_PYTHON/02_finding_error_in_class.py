class Rectangle:
    __length = 0 # private variable
    __breadth = 0 # private variable

    def __init__(self):
        #construction
        self.__length = 5
        self.__breadth = 3
        # print values of the private variable with 
        print(self.__length)
        print(self.__breadth)

rect = Rectangle() # object created 

print(rect.length)
print(rect.breadth)