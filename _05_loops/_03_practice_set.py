print("multiplication table of user number ")

a = int(input("enter a number"))

for i in range(11):
    print(i*a)
    i+=1

print("another method ")
n = int(input("enter 2nd number "))
for i in range(1 , 11 ):
    print(f"{n} * {i} = {n*i}")  # without taking f the output looks like  {n} * {i} = {n*i}
    # we use "f" to take the original values 

print("by using while loop ")
num = int(input("enter a number "))
i = 1
while(i<11):
    print(num*i)
    i+=1
print("check given number is prime or not ")
a = int(input("enter a number for checking prime without using loops "))

i = 2

if (a%i == 0):
      print("not prime ")
else:
        print("prime ")

b = int(input("enter a number for checking prime with using loops "))
for i in range(2,n):
     if(n%i == 0):
          print("number is prime")
          break
     else:
          print("not prime number ")