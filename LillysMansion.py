import time
import random
import sys
import os

#----------------------------------------
#colloooooororrrrrrrr yaey :3
#---------------------------------------

RESET   = "\033[0m"
RED     = "\033[31m"
YELLOW  = "\033[33m"
PURPLE  = "\033[35m"
GREY    = "\033[90m"
BLOOD   = "\033[91m"
PALE    = "\033[97m"
ICE     = "\033[96m"
GREEN   = "\033[32m"
BLUE    = "\033[34m"
CYAN    = "\033[36m"
BGREEN  = "\033[92m"
BYELLOW = "\033[93m"
BBLUE   = "\033[94m"
BPURPLE = "\033[95m"

#-------------------------------

def slide_moon(width=20, delay=0.05, gap=3, moon="🌙", total_volleys=3):
    try:
        volley_count = 0
        while volley_count < total_volleys:
            for pos in range(width):
                frame = " " * pos + moon
                print(f"\r\033[93m{frame.ljust(width + gap)}\033[0m", end="", flush=True)
                time.sleep(delay)
            volley_count += 1
            if volley_count >= total_volleys:
                break
            for pos in range(width - 1, -1, -1):
                frame = " " * pos + moon
                print(f"\r\033[93m{frame.ljust(width + gap)}\033[0m", end="", flush=True)
                time.sleep(delay)
            volley_count += 1
    except KeyboardInterrupt:
        print()

def glitch_shake(text, loops=4):
    for _ in range(loops):
        clear_screen()
        print("\n" * 5)
        print(" " * 5 + text)
        time.sleep(0.05)
        clear_screen()
        print("\n" * 5)
        print(" " * 2 + text)
        time.sleep(0.05)
    clear_screen()
    print("\n" * 5)
    print(" " * 4 + text)

def slow_print(text, delay=1.5):
    for line in text.split("\n"):
        print(line, flush=True)
        time.sleep(delay)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def ghost_attack():
    global player_hp
    print(f"{BLOOD} Ghosts turn {RESET}")
    ghost_dmg = random.randint(1,9)
    player_hp -= ghost_dmg
    time.sleep(1)

    print(f"{RED} the ghost attacked you for {ghost_dmg} damage!{RESET}")
    time.sleep(0.5)
    print(f"Your HP: {player_hp}")
def death(): 
    spaced_name = " ".join(name.upper())

    print()
    print(f"{BLOOD}+==================================+{RESET}")
    print(f"{BLOOD}||                                ||{RESET}")
    print(f"{ICE}||       L I L L Y ' S            ||{RESET}")
    print(f"{BLOOD}||                                ||{RESET}")
    print(f"{ICE}||       SUBJECT: {spaced_name:<17}||{RESET}")
    print(f"{BLOOD}||                                ||{RESET}")
    print(f"{GREY}||       PREVIOUS OWNER:          ||{RESET}")
    print(f"{RED}||       XXXXXXXXXXXXXX           ||{RESET}")
    print(f"{GREY}||       [ RECORD CORRUPTED ]     ||{RESET}")
    print(f"{BLOOD}||                                ||{RESET}")
    print(f"{RED}||       STATUS: DECEASED         ||{RESET}")
    print(f"{BLOOD}+==================================+{RESET}")



def ghost_fight(ghost_name, reward_letter=None):
    global player_hp, ghost_hp, coins

    ghost_hp = 30

    print(f"{ICE} {ghost_name} appears!{RESET}")

    while ghost_hp > 0 and player_hp > 0:
        slow_print("1. Shine Flashlight \n 2. Check Health")
        choice = input("> ")

        if choice == "1":
            ghost_hp -= 10
            print(f"{PURPLE} You stunned the ghost {RESET}")
            time.sleep(0.5)

            if ghost_hp > 0:
                ghost_attack()

        elif choice == "2":
            print(f"Ghost HP: {ghost_hp}")
            print(f"Your HP: {player_hp}")

        else:
            print(f"{GREY} invalid choice {RESET}")

    if ghost_hp <= 0:
        print(f"{ICE} you defeated the ghost!{RESET}")
        coins += 10
        print(f"{YELLOW} You earned 10 coins!{RESET}")

        if reward_letter is not None:
            if reward_letter not in letters:
                letters.append(reward_letter)
                inventory.append("Mysterious paper")

                print()
                slow_print(f"{PURPLE} The ghost dropped something... {RESET}")
                time.sleep(1)
                print(f"{YELLOW} You found a letter: {reward_letter}!{RESET}")

            else:
                print("You've already collected this letter.")

    elif player_hp <= 0:
        glitch_shake(f"{BLOOD} YOU LOST {RESET}")
        time.sleep(2)
        glitch_shake(f"{BLOOD} jOIn tHe rESt oF tHeM iN hElL {RESET}")
        time.sleep(2)
        death()

def room_one():
    global coins
    slow_print("You enter the sitting room...", delay=1.5)
    time.sleep(1)
    print("Something moves behind the curtains...")

    ghost_fight("Patricia", "V")

    print("The room falls silent...")

    choice = input("What would you like to do?: (1,2) ")
    while True:
        if choice == "1":
            print("You inspect the furniture...")
            time.sleep(1)
            print(f"{BLUE} you find a envelope, inside it contains a smudged out note{RESET}")
            time.sleep(1)
            print(f"{RED} he is not friendly you must- {RESET}")
            time.sleep(1.5)
            glitch_shake(f"{BLOOD} woah there! what did i warn you about.{RESET}")
            time.sleep(2)
            print(f"{GREEN} i think its best you move on{RESET}")
            break


        elif choice == "2":
            print("You find an old, dusty cabinet...")
            time.sleep(1)
            print(f"{BLUE} you open the door to find a small chest,{RESET}")
            Rcoins = random.randint(1, 20)
            print(f"{YELLOW} The chest contained {Rcoins} coins{RESET}")
            break
        else:
            print("Invalid choice.")
def empty_room():
    global coins

    print(f"{PURPLE} You enter a quiet study... {RESET}")
    time.sleep(1)

    slow_print("Books are scattered across the floor.")
    slow_print("A strange smell of dust fills the room.")
    slow_print("There doesn't seem to be anyone here.")

    while True:
        print()
        print("1. Search the desk")
        print("2. Inspect the bookshelf")
        print("3. Leave the room")

        choice = input("> ")

        if choice == "1":
            if not desk_searched:
                print("You search through the desk...")
                Rcoins = random.randint(1, 20)
                print(f"{YELLOW} You found {Rcoins} Coins! {RESET}")
                coins += Rcoins
                desk_searched = True
            else:
                print("You've already searched the desk.")

        elif choice == "2":
            print("You inspect the bookshelf...")
            print("Most of the books are empty.")
            print("One of them appears to have been ripped apart.")

        elif choice == "3":
            print("You leave the study...")
            break

        else:
            print("Invalid choice.")

def room_two():
    global coins
    slow_print("You enter the sitting room...", delay=1.5)
    time.sleep(1)
    print("Something moves behind the curtains...")

    ghost_fight("Koby", "I")

    print("The room falls silent...")

    choice = input("What would you like to do?: (1,2) ")

    if choice == "1":
        print("You inspect the furniture...")
        time.sleep(1)
        print(f"{BLUE} you find a book, the cover is all scribbled out you can vaguely make out the title{RESET}")
        time.sleep(1)
        print(f"{PALE} '▓▓ feast▓▓▓▓ landlord' {RESET}")
        time.sleep(1.5)
        glitch_shake(f"{BLOOD} what an odd book! these old tennants never taking care of property{RESET}")
        time.sleep(2)
        print(f"{GREEN} you should move on {RESET}")


    elif choice == "2":
        print("You find an old couch...")
        time.sleep(1)
        print(f"{BLUE} you shove your hand in the cushion,{RESET}")
        Rcoins = random.randint(1, 20)
        print(f"{YELLOW} you pulled out {Rcoins} coins{RESET}")


    else:
        print("Invalid choice.")

#variables 
lives = 5
coins = 0
letters = []
inventory = []
player_hp = 100
ghost_hp = 30
#GAME SOTRY START ____________________

slide_moon()
print()
print(f"{GREEN} Welcome to LILLYS Mansion. Who am i you ask?{RESET}")
time.sleep(2)
glitch_shake(f"{BLOOD} im #$%&^$@{RESET}")
time.sleep(0.5)
print()
print()
name = input(f"{GREEN} What is your name? ")
time.sleep(1)
print("so your name is", name, f"huh? i used to know someone of that name. they were{RESET}", f"{RED} too curious {RESET}")
time.sleep(3)
glitch_shake("\033[38;5;94mSLAM!\033[0m")
time.sleep(1)
slow_print(f"{GREEN} oh no! would you look at that \n the door is locked. guess your stuck in here. good luck {BLUE}{name}{RESET}")

time.sleep(2)
print()
glitch_shake(f"{BLOOD} oh! and before i forget {RESET}")
time.sleep(1)
slow_print(f"{GREEN} you'l need to learn how to defned yourself in here \n you see that last residents... \n didnt exactly leave, wouldnt want you to be caught off gaurd!")
time.sleep(2)
print()
slow_print(f"{GREEN} dont worry they're PRACTICALLY harmless. \n most of em anyways{RESET}")
time.sleep(1)
print()
print(f"{GREEN} oh look theres a resident now! hi barry!{RESET}")
time.sleep(1)
glitch_shake(f"{BLOOD} lEts plAY a LITtle gAmE {RESET}")

#tut battle 
ghost_fight("Barry")

print(f"{GREEN} wow you really can handle yourself guess i understimated you", name, f"{RESET}")
time.sleep(1)
print("The door is still locked")
time.sleep(1)
print(f"{GREEN} well, your not getting out of here anytime soon just by beating barry.")
slow_print(f"{GREEN} now then, why don't you have a look around? \n there might be something useful lying about. {RESET}")
time.sleep(2)
glitch_shake(f"{BLOOD} just dont touch anything important. {RESET}")

#room one :D

room_one()
print(letters)