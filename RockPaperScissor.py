import random
rand=random.randint(1,3)
if (rand==1):
    comp='rock'
elif(rand==2):
    comp='paper'
elif(rand==3):
    comp='scissor'
else:
    print('''Please select one from the below!
          1)Rock.
          2)Paper.
          3)Scissor.''')
You=input("Enter your choice.")
def game(You,comp):
    if(You=='rock'):
        if(comp=='rock'):
            return("Match Tie!")
        elif(comp=='paper'):
            return("Computer win!")
        elif(comp=='scissor'):
            return("You win!")
        else:
            return("Enter Valid choice")
    elif(You=='paper'):
        if(comp=='rock'):
            return("You win!")
        elif(comp=='paper'):
            return("Match Tie!")
        elif(comp=='scissor'):
            return("Computer win!")
        else:
            return("Enter Valid choice")
    elif(You=='scissor'):
        if(comp=='rock'):
            return("Computer win!")
        elif(comp=='paper'):
            return("You Tie!")
        elif(comp=='scissor'):
            return("Match Tie!")
        else:
            return("Enter Valid choice")
a=game(You,comp)
print(f"you choose {You}")
print(f"Computer choose {comp}")
print(a)