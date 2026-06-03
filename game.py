import random  
number=random.randint(1,50)
print("secret number is",number) 
print("guess the numbers between 1 and 50")
guess=int(input("let me know ur guess:"))
if guess==number:
    print("great u r a genius")
else:    print("sorry u r wrong the number")