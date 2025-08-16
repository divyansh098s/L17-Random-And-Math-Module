import random 
playing = True
number = str(random.randint(1,100))
print("I Will Generate A Number From 1 To 100 , And You Have To Guess The Number One Digit At A Time.")
print("The Game Ends When You Guess The Number ! ")
while playing :
    guess = input("Give Me Your Best Guess ! \n")
    if number == guess :
        print("You Win The Game")
        print("The Number Was",number)
        break
    elif number > guess :
        print("Your Guess Is Low , Try Again ! ")
    else :
        print("Your Guess Is High , Try Again !  \n")