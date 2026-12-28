def pattern_print(n):
    if (n == 0):
        return 
    else:
      print("*" *n)
      pattern_print(n-1)

n = int(input("enter a number "))
pattern_print(n)