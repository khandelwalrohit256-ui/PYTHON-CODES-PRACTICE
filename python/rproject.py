import random as rn


def play_game(max_number):
    chance = 10
    computer_number = rn.randint(1, max_number)

    while chance >= 1:
        try:
            user_number = int(input(f"Guess a number between 1 and {max_number}-> "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if user_number == computer_number:
            print("Great, you win the game in", 11 - chance, "chance.")
            return

        if chance == 1:
            print("You lost the game. The number was", computer_number)
            return

        if user_number < computer_number:
            print("No, this number is small compared to the computer number.")
        else:
            print("No, this number is high compared to the computer number.")

        chance -= 1
        print("You have only", chance, "chance left.")


def choose_game():
    while True:
        inp = input("Which type game you want (Easy(1-25), Medium(1-50), Hard(1-100))-> ").lower()

        if inp == "easy":
            play_game(25)
            return
        if inp == "medium":
            play_game(50)
            return
        if inp == "hard":
            play_game(100)
            return

        print("Please type the right word: Easy, Medium, or Hard.")


def play_again():
    while True:
        user_input = input("Do you want to play again this game (yes/no)-> ").lower()

        if user_input == "yes":
            choose_game()
        elif user_input == "no":
            print("Aapka din shubh ho.")
            exit()
        else:
            print("Please type yes or no.")


name = input("Please Enter Your Good Name -> ").capitalize()
print("Welcome", name, ".")

while True:
    play_game_input = input('If you want to play game type "Play Game" or for exit type "Exit"-> ').lower()

    if play_game_input == "play game":
        choose_game()
        play_again()
    elif play_game_input == "exit":
        print("Aapka din shubh ho.")
        exit()
    else:
        print('Sorry, please type only "Play Game" or "Exit".')
