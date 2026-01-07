import random
n=random.randint(1,100)
a=0
guesses=0
while(a!=n):
    a=int(input("Enter number: "))
    if(a>n):
        print("Your number is greter")
        guesses+=1
    elif(a<n):
        print("Your number is smaller")
        guesses+=1

print(f"Your number is Right and {guesses} guess you take")