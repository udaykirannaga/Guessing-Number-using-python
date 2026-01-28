# import random coz need generate a random number
import random 
# creating function to call because we can use code any number of times
def guessing_num():
    print("🎯 Welcome to Number Guessing Game!")
    print("🤔Guess a Number between 1 to 100")
# Here using random.randint= generate a random num in between(randinit) on 1 to 100 thats it 
    secret_number=random.randint(1,100)
# Attemts initially zero
    Num_of_attempts=0
# Maximum attepmts are 7
    max_attempts=7
    while Num_of_attempts<max_attempts:
        try:
            guess=int(input("Enter your Guess Number :"))
            Num_of_attempts=Num_of_attempts+1
            # Num_of_attempts+=1
# If your gueesing number is less or greater than secret num this condition will be apply
            if (guess<1) or (guess>100):
                print("Please Enter number between 1 to 100")
# If your guessing number is only less than secret num this conditon will be apply
            elif (guess<secret_number):
                print("Too Low Try Again")
# If your guessing number is only greater than secret num this conditon will be apply
            elif (guess>secret_number):
                print("Too High Try Again")
# Finally gues num is correct this condition will be apply
            else:
                print(f"Congratulations You guessed it with {Num_of_attempts} attempts")
                break
# It trows and handle the error if you give any value except integer
        except ValueError:
            print("Invalid input! Enter a valid number")
# Shows the correct value and if you finished your attempts
    else:
        print("You Finished all your attempts :")
        print(f"Correct number is {secret_number}")

# Want to play again

def play_again():
    while True:
        guessing_num()
        choice=input("Do you want to play again? (y/n):")
        if choice!="y":
            print("Thank You for playing")
            break
play_again()
