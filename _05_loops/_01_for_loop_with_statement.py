print("loop with steps")
for i in range(0,80,4):  # the numbers are appears with 4 steps 4,8,12,likewise 
    print(i)

print(" break statement ")
for i in range(100):
    if( i == 30):   # it takes only first 30 numbers from 0 
        break
    print(i)


print("continue statement")
for i in range (10):
    if( i == 5 ):  # 3 it skips the 5 and continue the peocess 
        continue
    print(i)

print("pass statement ")
l = [2,3,4]
for item in l:
  pass    # when we wants to skip this process for now then we use pass
   
    
   