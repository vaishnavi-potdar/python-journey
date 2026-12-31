f = open("newstory.txt")

lines = f.readlines()   # it gives all lines one by one 

print(lines ,type(lines))

f.close()