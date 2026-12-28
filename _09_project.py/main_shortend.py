""" 
 1 for snake
 -1 for water
 0 for gun
"""
import random

computer = random.choice([-1,0,1])
youstr = input("enter your choice : ")
youDict = {"s" : 1, "w" : -1, "g" : 0}
reversedict = {1:"snake", -1:"water", 0:"gun"}

you = youDict[youstr]

print(f"you chose {reversedict[you]} \ncomputer chose {reversedict[computer]}")

if(computer == you):
    print("its a draw ")

else:
 if((computer - you ) == -1 or (computer - you ) == 2):
    print("you lose")
 else:
    print("you win")