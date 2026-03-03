# importing stuff
from rich import print
import random

# generating number
num = random.randint(1, 100)
print("number guessing game")

# for loop

for i in range(11):
    guess = input("input a number between 1 and 100: ")
    if not guess.isdigit():
        print("[bold red]input an actual number dumbass[/bold red]\n")
        continue
    distance = (abs(num-int(guess)))
    tries_left = 10-i
    print("you have ", tries_left, "tries left")

    if distance == 0:
        print("[bold green]CONGRATULATIONS \n correct guess[/bold green]")
        break
    elif distance <= 5:
        print("very close")
    elif distance > 5 and distance <= 10:
        print("close")
    elif distance > 10 and distance < 30:
        print("far-ish")
    elif distance > 30:
        print("far")
    if tries_left == 0:
        print(
            "[bold red]YOU FAIL AND ARE A NIGGABOY[/bold red] \n the correct number was")
        print("the correct number was", num)
        break
