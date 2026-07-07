secret = 5
guess_count = 0
guess_limit = 3
while guess_count < guess_limit:
    guess= int(input("Enter your guess number: "))
    guess_count = guess_count+1
    if guess == secret:
        print("yay! You guessed it")
        break
else:
     print("oops! you failed")
    