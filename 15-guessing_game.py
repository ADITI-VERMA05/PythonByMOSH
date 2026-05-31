secret_number = 9
guess_count = 1
guess_limit = 3
while guess_count <= guess_limit:
    Guess = int(input("Guess: "))
    guess_count += 1
    if Guess == secret_number:
        print("you won!")
        break
# In PYTHON while loop optionally has an else part
else:
    print("sorrie, you failed!")