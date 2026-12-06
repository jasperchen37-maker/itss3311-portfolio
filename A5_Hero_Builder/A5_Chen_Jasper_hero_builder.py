# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 5: Hero Builder Toolkit
# Student Name: Jasper Chen
# Date: 10/03/2026
# File: A5_Chen_Jasper_hero_builder.py
#
# Description:
# A menu-driven RPG toolkit: create a hero, roll for damage,
# and level up. No recursion anywhere in this program.
# Uses: functions, parameters, default parameters, return values
# =========================================================

import random

#Step 1: create_hero()
# Define create_hero with a name parameter and a role
# parameter that defaults to "Warrior"
def create_hero(name, role="Warrior"):
    # return a string like "Jasper the Warrior"
    rtn_str = name + " the " + role
    return rtn_str
    return f"{name} the {role} has entered the realm!"

hero_description = create_hero ("Jasper", "Warrior")

with open ("hero.txt", "w") as f: 
    f.write(hero_description)
with open ("hero.txt", "r") as f:
    saved_hero = f.read ()

print ("Loaded from file: ", saved_hero)

# Step 2: roll_damage()
# Define roll_damage with a weapon parameter and a bonus
# parameter that defaults to 0
def roll_damage(weapon, bonus=0):
    # roll a random base damage from 1 to 10
    base = random.randint(1, 10)

    # return the total damage AND a message describing it
    # Example message: "Sword deals 10 + 5 bonus = 15 damage!"
    total = base + bonus
    rtn_str2 = weapon + " deals " + str(base) + " + " + str(bonus) + " bonus = " + str(total) + " damage!"
    return total, rtn_str2

# Step 3: level_up()
# Define level_up with a current_level parameter and an
# xp_earned parameter that defaults to 50
def level_up(current_level, xp_earned=50):
    # figure out how much XP is needed (current_level * 100)
    xp_needed = current_level * 100

    # if xp_earned is enough, return current_level + 1
    # otherwise, return current_level unchanged
    if xp_earned > xp_needed:
        return current_level + 1 # Level-up
    else:
        return current_level # Fail to level-up

# Step 4: The Menu Loop
# Loop until the player quits
playing = True
while playing:
    print("1) Create a Hero")
    print("2) Roll for Damage")
    print("3) Level Up")
    print("Q) Quit")
    choice = input("Choose an option: ")

    if choice == "1":
        # ask for a name, ask Y/N for default role,
        name = input("Enter hero name: ")
        default_role = input("Use default role (Warrior)? (Y/N): ")
        # call create_hero(), and print the result
        if default_role.upper()  == "N":
            new_role = input("Enter role: ")
            name_title = create_hero (name, new_role)
        else:
            name_title = create_hero (name)        
        print(f"{name_title} has entered the realm!")
    elif choice == "2":
        # ask for a weapon, ask Y/N for default bonus,
        # call roll_damage(), and print the result        
        weapon = input("Enter weapon: ")
        default_bonus = input("Use default bonus (0)? (Y/N): ")
        if default_bonus.upper()  == "N":
            new_bonus = int(input("Enter bonus: "))
            total_damage, msg = roll_damage (weapon, new_bonus)            
        else:
            total_damage, msg = roll_damage (weapon)                 
        print (msg)
    elif choice == "3":
        # ask for current level, ask Y/N for default XP,
        level = int(input("Enter current level (integer): "))
        default_xp = input("Use default XP gain (50)? (Y/N): ")
        if default_xp.upper()  == "N":
            new_xp = int(input("Enter XP gain: "))
            new_level = level_up (level, new_xp)      
        else:
            new_level = level_up (level)
        # call level_up(), and print the result
        if new_level == level:
            print(f"Not enough XP to level up. Still level {level}.")
        else:
            print(f"Enough for level up. New level {new_level}.")            
    elif choice.upper() == "Q":
        print("Farewell, adventurer!")
        playing = False