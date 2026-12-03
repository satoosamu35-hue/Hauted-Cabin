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
            letters.append(reward_letter)
            inventory.append("Mysterious paper")

            print()
            slow_print(f"{PURPLE} The ghost dropped something... {RESET}")
            time.sleep(1)
            print(f"{YELLOW} You found a letter: {reward_letter}!{RESET}")

    elif player_hp <= 0:
        glitch_shake(f"{BLOOD} YOU LOST {RESET}")
        time.sleep(2)
        glitch_shake(f"{BLOOD} jOIn tHe rESt oF tHeM iN hElL {RESET}")
        time.sleep(2)
        death()
        sys.exit()


def room_one():
    global coins
    slow_print("You enter the sitting room...", delay=1.5)
    time.sleep(1)
    print("Something moves behind the curtains...")

    ghost_fight("Patricia", "V")

    print("The room falls silent...")

    while True:
        choice = input("What would you like to do?: (1,2) ")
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
            coins += Rcoins
            break
        else:
            print("Invalid choice.")
def empty_room():
    global coins
    desk_searched = False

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

    ghost_fight("Koby", "A")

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
        coins += Rcoins


    else:
        print("Invalid choice.")
def room_three():
    global coins
    slow_print("You enter the dining room...", delay=1.5)
    time.sleep(1)
    print("Something moves under the tablecloth...")

    ghost_fight("beatrice", "R")

    print("The room falls silent...")

    choice = input("What would you like to do?: (1,2) ")

    if choice == "1":
        print("You inspect the items on the dining table...")
        time.sleep(1)
        print(f"{BLUE} you find a pocket watch, the picture inside is all scratch out{RESET}")
        time.sleep(1)
        print(f"{PALE} 'you see the vague photo of a man ' {RESET}")
        time.sleep(1.5)
        glitch_shake(f"{BLOOD} what an weird item! these old tennants always leaving stuff lying around{RESET}")
        time.sleep(2)
        print(f"{GREEN} you should move on {RESET}")


    elif choice == "2":
        print("You find a breifcase...")
        time.sleep(1)
        print(f"{BLUE} you you open the case on the table{RESET}")
        Rcoins = random.randint(1, 20)
        print(f"{YELLOW} you pulled out {Rcoins} coins{RESET}")
        coins += Rcoins
    else:
        print("Invalid choice.")
def room_four():
    global coins
    slow_print("You enter the nursery...", delay=1.5)
    time.sleep(1)
    print("Something moves behind the cradle...")

    ghost_fight("OLiver", "I")

    print("The room falls silent...")

    choice = input("What would you like to do?: (1,2) ")

    if choice == "1":
        print("You inspect the crib...")
        time.sleep(1)
        print(f"{BLUE} you find a small blanket ripped up the emborided tore up but you can make out a couple of words {RESET}")
        time.sleep(1)
        print(f"{PALE} '▓▓▓▓▓▓ how could you' {RESET}")
        time.sleep(1.5)
        glitch_shake(f"{BLOOD} wow that mustve been a strong baby! these people must be some weirdos {RESET}")
        time.sleep(2)
        print(f"{GREEN} you should move on {RESET}")


    elif choice == "2":
        print("You find an uneven moblie haning from the roof...")
        time.sleep(1)
        print(f"{BLUE} you pull at the strings,{RESET}")
        Rcoins = random.randint(1, 20)
        print(f"{YELLOW} you pulled off {Rcoins} coins{RESET}")
        coins += Rcoins


    else:
        print("Invalid choice.")

def room_five():
    global coins
    slow_print("You enter the portrait...", delay=1.5)
    time.sleep(1)
    print("a painting falls...")

    ghost_fight("Madeline", "A")

    print("The room falls silent...")

    choice = input("What would you like to do?: (1,2) ")

    if choice == "1":
        print("You look at the portraits...")
        time.sleep(1)
        slow_print(f"{BLUE} one of the prainting is ripped and painted over with black {RESET}")
        time.sleep(1)
        print(f"{PALE} 'you see the vague photo of a man similar to the one from the pocket watch' {RESET}")
        time.sleep(1.5)
        glitch_shake(f"{BLOOD}these rude ghosts! recking everything i own. {RESET}")
        time.sleep(2)
        print(f"{GREEN} you should move on {RESET}")


    elif choice == "2":
        print("You find a supplies case...")
        time.sleep(1)
        print(f"{BLUE}  you open the case on the table{RESET}")
        Rcoins = random.randint(1, 20)
        print(f"{YELLOW} you pulled out {Rcoins} coins{RESET}")
        coins += Rcoins
    else:
        print("Invalid choice.")
def room_six():

    global coins
    slow_print("You enter the basement...", delay=1.5)
    time.sleep(1)
    print("Something moves...")

    ghost_fight("Silas", "N")

    print("The room falls silent...")

    choice = input("What would you like to do?: (1,2) ")

    if choice == "1":
        print("You inspect the room...")
        time.sleep(1)
        print(f"{BLUE} there isnt anything here{RESET}")
        time.sleep(1)
        print(f"{PALE} 'you hear the door behind you' {RESET}")
        time.sleep(1.5)
        glitch_shake(f"{BLOOD} what did i tell you about stayin out of places you shouldnt be{RESET}")
        time.sleep(2)
        print(f"{GREEN} you should move on {RESET}")


    elif choice == "2":
        glitch_shake(f"{BLOOD} WHAT MAKE YOU THINK YOU GET A CHOICE")
    else:
        print("Invalid choice.")


def ending():
    global lives

    print()
    glitch_shake(f"{BLOOD} YOU FOUND THE EXIT. {RESET}")
    time.sleep(1)

    slow_print(f"{GREEN} well... look at you. you actually made it.")
    slow_print("now there's just one little thing left.")
    time.sleep(1)

    print(f"{PURPLE} The letters you've collected: {RESET}")

    scrambled_letters = letters.copy()
    random.shuffle(scrambled_letters)

    print(f"{YELLOW}{'  '.join(scrambled_letters)}{RESET}")

    print()
    slow_print("put them together. tell me my name.")
    time.sleep(1)

    while lives > 0:
        print(f"{RED} Chances remaining: {lives}{RESET}")
        guess = input("My name is... ").strip().upper()

        if guess == "VARIAN":
            print()
            glitch_shake(f"{BGREEN} CORRECT. {RESET}")
            time.sleep(1)

            slow_print(f"{GREEN} ...so you figured it out.")
            slow_print("my name is Varian.")
            time.sleep(1)

            print(f"{GREEN} congratulations, {name}. you escaped. {RESET}")
            return

        else:
            lives -= 1
            print(f"{RED} incorrect. try again. {RESET}")
            time.sleep(1)

    print()
    glitch_shake(f"{BLOOD} YOU HAVE RUN OUT OF CHANCES. {RESET}")
    time.sleep(2)
    death()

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
room_two()
empty_room()
room_three()
room_four()
empty_room()
room_five()
room_six()

ending()
