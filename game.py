import random

# Initial Variables #

number = random.randint(-1000, 1000) # The number the player has to guess #


# Main Function #

def run():
    guessed = int(input('What is your guess? '))
    if guessed > number:
        print('Too high!')
        run()
    if guessed < number:
        print('Too low!')
        run()
    if guessed == number:
        print('You win!')
        
# Run the function #
run()