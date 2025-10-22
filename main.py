#Hangman Game
from wordlist import words
import random



#dictionary of key:()  **the key is going to represent the incorrect number of guesses***

hangman_art = {0:("   ",
                  "   ",
                  "   "),
               1:(" ○ ",
                  "   ",
                  "   "),
               2:(" ○ ",
                  " | ",
                  "  "),
               3:(" ○ ",
                  "/| ",
                  " "),
               4:("  ○ ",
                  " /|\\",
                  " "),
               5:("  ○ ",
                  " /|\\ ",
                  " /"),
               6:("  ○ ",
                  " /|\\",
                  " / \\ ")}

def display_man(wrong_guesses):
    for line in hangman_art[wrong_guesses]:
        print(line)

def display_hint(hint):
    print (" ".join(hint))

def display_answer(answer):
    print(f"Your word is {answer}")

def main():
    answer= random.choice(words)
    hint =["_"]* len(answer)
    wrong_guesses=0
    guessed_letters= set()   #in python, you have to use the set function to create an empty set
    is_running=True

    while is_running:
        display_man(wrong_guesses)
        display_hint(hint)
        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not " " or not guess.isalpha():
            print ("Invalid input")
            continue

        if guess in guessed_letters:
            print(f"{guess} is already guessed")
            continue

        guessed_letters.add(guess)

        if guess in answer:
            for i in range(len(answer)):
                if answer[i]== guess:
                    hint[i] = guess

        else:
            wrong_guesses += 1

        if "_" not in hint:
            display_man(wrong_guesses)
            display_answer(answer)
            print("You WIN!!!")
            is_running = False

        elif wrong_guesses >=len(hangman_art)-1:
            display_man(wrong_guesses)
            display_answer(answer)
            print("You LOSE!!!")
            is_running = False


if __name__=="__main__":
    main()

