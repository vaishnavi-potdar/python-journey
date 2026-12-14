friends = ["aryan", "mayuresh" ,"anup" ,"makrand" ,"fahad", 4046 , 8.5 , False  ]
print(friends)

friends.append("potdar")  # at the end it adds the input

print(friends)
l1 = [1,5,7,3,2,4,9,7,6,4]
l1.sort()
print(l1)

l1.reverse()
print(l1)
#9, 7, 7, 6, 5, 4, 4, 3, 2, 1

l1.insert( 3 , 4046)
print(l1)
#[9, 7, 7, 4046, 6, 5, 4, 4, 3, 2, 1]

l1.pop(2)  # 7  is deleted here 
#print(l1.pop(2))   it show the deleted value
print(l1)  #9, 7, 4046, 6, 5, 4, 4, 3, 2, 1

