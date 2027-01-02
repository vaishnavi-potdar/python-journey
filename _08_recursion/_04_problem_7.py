# a function to remove a given word from a list and strip it at the same time
print("just remove the given word from list ")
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
            n.append(i.strip(w))  # The .strip() method removes specified characters from the beginning and end of a string
    return n 

listt = ["harry","rohan", "shubham", "an"]
print(remm(listt , "an")) #Important: .strip("an") does NOT remove "an" from the middle of a word.