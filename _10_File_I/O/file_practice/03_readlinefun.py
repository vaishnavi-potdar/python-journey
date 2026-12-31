file = open("newstory.txt")

lines = file.readline()
print(lines , type(lines)) 

lines1 = file.readline()
print(lines1 , type(lines1)) 

lines2 = file.readline()
print(lines2 , type(lines2)) 

line3 = file.readline()
print(line3 , type(line3))   # itstore  as a string 

file.close()