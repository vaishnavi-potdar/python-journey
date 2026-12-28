def calculatesum(n):
    """the sum formula is
      5 = 5 + 4 + 3 + 2 + 1 
    
    """ 
    if (n == 1):
        return 1
    sum = n + calculatesum(n-1)
    return sum

num = int(input("enter the sum "))
print(calculatesum(num))