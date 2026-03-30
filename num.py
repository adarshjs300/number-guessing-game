import random
print("Hi everyone !.. All the best everyone .. If you the match don't worry , better luck next time")

low = int(input("Enter the low number:"))

high = int(input("Enter the higher number:"))

num = random.randint(low,high)
ch=6 #number of chance 
gc=0 # guessing counter

while(gc<ch):
    gc += 1
    guess = int(input("Enter the guessing number:"))

    if guess == num:
        print(f"Correct! the number is{num}.you guesses in it {gc}..attempt")
        break
    elif gc >= ch and num != num:
        print(f"Sorry!.. the number was {num}. Better lucknext time")

    elif guess >= num:
        print("To high!.. try lower number:")

    elif guess <= num:
        print("Too low!.. try higher number:")
