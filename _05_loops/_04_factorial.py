num = int(input("enter a number "))

fact = 1

for i in range(1,num+1):
    fact = fact*i
    

print(fact)

print("using while loop ")
n = int(input("enter a number "))
i = 1
factorial = 1
while(i<=n):
    factorial=factorial*i
   # i+=1
print(factorial)