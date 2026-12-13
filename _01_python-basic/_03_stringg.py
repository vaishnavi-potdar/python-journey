name = "va is hnavi"
grade = 'A'

#string operations 

print(name.upper()) # the operations performed on the string , its not affect the original string 
print(name) # string in python are immutable , the output will prints the original string 

print(name.find("is"))  # index => position
# if we are searching the non existed value in this case it return the -1 

# replace  
print(name.replace("v","p")) 

# check for presence 
print('s' in name)  # 'in' is a keyword that is reserved value in python we cannot use it as a variable 
