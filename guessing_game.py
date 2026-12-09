import random
secret_number=random.randint(1,50)
attempts=3
i=1
print("====================================")
print("WELCOME TO THE NUMBER GUESSING GAME!")
print("THE GAME HAS PICKED A RANDOM NUMBER BETWEEN 1 AND 50")
print("BUT THERE IS A TWIST!")
print("YOU HAVE ONLY 3 ATTEMPTS TO WIN, GOOD LUCK!")
print("=====================================")
while i<=attempts:
    number=int(input("Enter your number here:"))
    if number< secret_number:
        print("GO HIGHER")
    elif number> secret_number:
        print("GO LOWER")
    else:
        print("BOOM! YOU GUESSED RIGHT")
        break
    i+=1
print("THE SECRET NO. WAS:",secret_number)
print("GAME OVER")
print("I HOPE U ENJOYED!")
