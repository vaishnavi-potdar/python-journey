def f_to_c(f):
    return 5*(f-32)/9

f = int(input("enter temp in f "))
c = f_to_c(f)
print(round(c,2))   # rounf function takes only limited digtis after point here we take only 2 