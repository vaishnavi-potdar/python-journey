print ("this is type casting")
age = input("enter ur age ")

print(age , type(age)) # by default python stores the type of any variable is str

# print(age + 1)  # it can't concatenate the string and int 

new_age = int(age) + 1

print(new_age) 
print(float(new_age))

print("this is type conversion") # python automatically detect type and done process

print(1 + 2.5)   #implicit
print(1 + int(2.999))  # this is type casting it take only 2 not 2.999   #explicit

# we practice a question 

num1 = int(input("enter 1st value "))
num2 = int(input("enter 2st value "))

sum = num1+num2

print("sum is " ,sum)

