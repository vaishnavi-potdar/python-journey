# a function to remove a given word from a list and strip it at the same time
def rem(l,word):
    for item in l:
        l.remove(word)    # it removes the given word in list 
        return l
    
lis = ["vaishnavi", "is", "a" ,"good" ,"vi"]
print(rem(lis,"vi"))     # the given word for remove is "vi"

print("now strip here ")

def remm(listt , w):
    n = []
    for i in listt:
        if not(i == w):
            n.append(i.strip(w))  # from the list remove the word where it is appered even if itis inside the other word it will removesd
    return n 

listt = ["harry","rohan", "shubham", "an"]
print(remm(listt , "an"))