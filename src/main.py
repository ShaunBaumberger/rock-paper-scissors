import random
# Asics for rock, paper and scissors
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

# Rock, paper and scissors as a list
images = [rock, paper, scissors]

# Storing the choice of the user as an integer
users_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper, 2 for Scissors.\n"))

# Generating and printing the random computer choice using the choice method from the random module
computer_choice = random.randint(0, 2)

# printing the user's choice and the computer choice as the asics
images = [rock, paper, scissors]
print(images[users_choice])
print("Computer chose:")
print(images[computer_choice])

# Making sure that wrong inputs lead to a loss by the user.
if users_choice < 0 or users_choice > 2:
    print("Invalid number, you lose!")

# it the game is a draw
elif users_choice == computer_choice:
    print("It's a draw")

# Using the fact that if the choice of the user is 1 bigger than the choice of the computer, the user wins.
# Using modulo for the case, where user would need 3 (scissors which is 2 and one bigger) to win
# But 3 is not in the list, so using modulo to basically change the 3 into a 0, thereby making rock beat scissors.
elif users_choice == (computer_choice + 1) % 3:
    print("You win!")
else:
    print("You lose")
