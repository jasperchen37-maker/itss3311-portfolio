# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 7: Hero Builder Part 3
# Student Name: Jasper Chen
# Date: 2026/10/31
# File: A7_Chen_Jasper_Hero_Builder_Part3.py
#
# Description:
# Makes Hero Builder crash-proof with exceptions and
# assertions, and proves it with plain assert tests.
# Uses: try/except/else/finally, raise, assert, file I/O
# =========================================================
#
# DEBUG NOTE:
# Not exactly a bug but an environment problem
# When I first ran this I expect no saved hero exists
# so we will just use a guest hero
# I am surprised to see the file damaged message
# which means there is a saved hero file but the format is not correct
# I used file exploer to go to the same directory as this python file
# and to my surprise there is already a hero_save.txt file there
# when I opened it I realized that was the file generated
# when I was still trying to make A6 work
# so its format is incorrect, but the file was saved nonetheless
# when this python program tries to read it
# the file damaged message comes up
# which is the correct behavior just unexpected to me
# I also found an A6 output hero_save2.txt in correct format
# When I change code to read from that file it reads successfully
# and all information was used in the battle report
# so I unexpectedly tested two more use cases
 
import random
import datetime

log_file_path = "battle_log.txt" 
SAVE_FILE = "hero_save.txt"
 
# TODO: Paste roll_damage and level_up from A5 here.
# TODO: Add this as the FIRST line inside roll_damage:
#       assert bonus >= 0, "Bonus can't be negative"

def roll_damage(weapon, bonus=0): # TODO):
    # Parameter check, use assert here
    assert bonus >= 0, "Bonus can't be negative"
    
    # TODO: roll a random base damage from 1 to 10
    base = random.randint(1, 10) # TODO)

    # TODO: return the total damage AND a message describing it
    # Example message: "Sword deals 10 + 5 bonus = 15 damage!"
    total = base + bonus
    rtn_str2 = weapon + " deals " + str(base) + " + " + str(bonus) + " bonus = " + str(total) + " damage!"
    return total, rtn_str2 # TODO


def level_up(current_level, xp_earned=50): # TODO):
    # TODO: figure out how much XP is needed (current_level * 100)
    xp_needed = current_level * 100 # TODO
    if xp_earned >= xp_needed: # TODO:
        return current_level + 1 # TODO
    else:
        return current_level # TODO
    

# TODO: Paste your get_level() from the Lecture 12 mini-task.
# It keeps asking until the level is a whole number 1-20.
# Reminder: raise ValueError inside the try so ONE except
# handles both letters and out-of-range numbers.
def get_level():
    while True:
        try:
            level = int(input("Enter hero level (1-20): "))
            # TODO: raise ValueError if level is out of range
            if not (1 <= level <= 20):
                # User input check, raise error here for execption handling
                raise ValueError("Your level is outside the permitted range.")
            return level
        except ValueError:
            # Actual exception handling
            print("Invalid level. Enter a whole number from 1 to 20.")
 
# Same idea as get_level(), but 0 is allowed (the hero fled)
# and negative numbers are not.
def get_rounds():
    while True:
        try:
            rounds = int(input("Rounds fought (0 if the hero fled): "))
            # TODO: raise ValueError if rounds is negative
            if rounds < 0:
                raise ValueError("Your rounds is negative.")            
            return rounds
        except ValueError:
            print("Invalid rounds. Enter a whole number, 0 or more.")

# TODO: Write average_damage(total, rounds).
# Two problems, two tools:
#   - negative total = a BUG in our code -> assert
#   - zero rounds = can really happen   -> try / except
def average_damage(total, rounds):
    # TODO: assert total >= 0 with the message "Total damage can't be negative"
    # negative total = a BUG in our code -> assert
    assert total >= 0, "Total damage can't be negative"
    
    result = 0
    # zero rounds = can really happen   -> try / except
    try:
        result = total/rounds
        # TODO: return total divided by rounds
    except ZeroDivisionError:
        # Exception handling div by 0
        print("Successfully caught division by zero!")    
    finally:
        return result



# Most of load_hero is given. Fill in the three TODO spots.
# It returns None if anything goes wrong.
def load_hero(filename):
    hero = None
    try:
        with open(filename, "r") as f:
            line = f.read().strip()
        # A damaged file has the wrong number of fields, so this
        # line raises ValueError
        name, role, hero_id, email = line.split(",")
    except FileNotFoundError:
        print("No saved hero found. Using a guest hero.")
    except ValueError:
        # TODO: print "Save file is damaged. Using a guest hero."
        print ("Save file is damaged. Using a guest hero.")
    else: # only run if try succeeds with no error
        # TODO: build hero = {"name": ..., "role": ...}
        hero = {"name": name, "role": role, "hero_id": hero_id, "email": email}
    finally: # run unconditionally, with or without except error
        # TODO: print "Guild records check complete."
        print ("Guild records check complete.")
    return hero


# TODO: Write run_battle(weapon, bonus, rounds).
# Use a for loop: call roll_damage once per round, print
# "Round N: <message>", add the damage to a running total,
# and return the total.
def run_battle(weapon, bonus, rounds):
    total = 0
    # TODO: for loop over the rounds
    i = 0
    for i in range(rounds):
        rtn_total, rtn_str = roll_damage(weapon, bonus)
        print (f"Round {i+1}: {rtn_str}")
        total += rtn_total
        i +=1
    return total
 
def print_report(hero, level, rounds, total, average, new_level):
    print()
    print("===== BATTLE REPORT =====")
    print(f"Hero: {hero['name']} the {hero['role']}")
    print(f"Level: {level}")
    print(f"Rounds fought: {rounds}")
    print(f"Total damage: {total}")
    print(f"Average damage per round: {average:.1f}")
    # TODO: if new_level is higher than level, print
    #       "LEVEL UP! <name> is now level <new_level>!"
    if new_level > level:
        print (f"LEVEL UP! {hero['name']} is now level {new_level}!")
    print("=========================")


# Plain assert tests. No input() allowed in a test!
def test_average_normal():
    # TODO: assert average_damage(30, 3) == 10
    assert average_damage(30, 3) == 10, "average_damage (30,3) result is incorrect!"
 
def test_average_zero_rounds():
    # TODO: assert average_damage(25, 0) == 0
    assert average_damage(25,0) == 0, "average_damage (25,0) result is incorrect!"
    
def test_average_negative_total():
    # To prove an error happens: call it inside try, set a flag
    # in the except, then assert on the flag AFTER the try/except.
    raised = False
    try:
        # TODO: call average_damage(-5, 2)
        average_damage(-5,2)
    except AssertionError:
        raised = True
        print("Successfully caught a negative Total Damage error! ")            
    assert raised, "Negative total should have raised AssertionError"
 
def test_level_up():
    # TODO: assert level_up(1, 100) == 2   (exactly enough XP)
    assert level_up(1, 100) == 2, "exactly enough XP"
    # TODO: assert level_up(1, 50) == 1    (not enough XP)
    assert level_up(1, 50) == 1, "not enough XP"
    
def run_tests():
    # TODO: call every test function, then print "All tests passed!"
    test_level_up()
    test_average_negative_total()
    test_average_zero_rounds()
    test_average_normal()
    print ("All tests passed")


def main():
    run_tests()
    print("Welcome to Hero Builder Part 3: Battle Report!")
    hero = load_hero(SAVE_FILE)
    # TODO: if hero is None, use {"name": "Guest", "role": "Warrior"}
    if hero == None:
        hero = {"name": "Jasper", "role": "Warrior"}
    level = get_level()
    rounds = get_rounds()
    bonus = level // 5
    total = run_battle("Sword", bonus, rounds)
    average = average_damage(total, rounds)
    new_level = level_up(level, total * 10)
    print_report(hero, level, rounds, total, average, new_level)


try:
    main()
    # Define the success message
    log_message = f"[{datetime.datetime.now()}] SUCCESS: main() completed. \n"

except AssertionError as e:
    # 2. Capture any errors that occur during the run
    print(f"An error occurred: {e}")
    
    # Define the failure message with the error details
    log_message = f"[{datetime.datetime.now()}] ERROR: Process failed. {str(e)}\n"

finally:
    # 3. This block ALWAYS runs, guaranteeing the log is appended
    try:
        with open(log_file_path, "a", encoding="utf-8") as log_file:
            log_file.write(log_message)
        print("Log successfully appended.")
    except NameError:
        # Handles the rare case where log_message wasn't initialized before a crash
        with open(log_file_path, "a", encoding="utf-8") as log_file:
            log_file.write(f"[{datetime.datetime.now()}] CRITICAL: Script crashed before log message was set.\n")
