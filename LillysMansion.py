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

class player:
    def __init__(self):
        self.health = 100
        self.max_health = 100
        self.coins = 0 
        self.inventory = ["SuperVac", "flashlight", "phone", "mansion map"]  
        self.flashlight_on = False
        self.vacuum_power = 1 
        self.location = "entrance"  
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

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

#GAME SOTRY START ____________________

slide_moon()
print()
print(f"{GREEN} Welcome to LILLYS Mansion. Who am i you ask?{RESET}")
time.sleep(1)
glitch_shake(f"{BLOOD} im #$%&^$@{RESET}")
name = input(f"{GREEN} What is your name?")
print("so your name is", name, f"huh? i used to know someone of that name. they were{RESET}", f"{RED} too curious {RESET}")


