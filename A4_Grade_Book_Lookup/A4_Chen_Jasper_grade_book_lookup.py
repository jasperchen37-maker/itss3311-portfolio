# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name: Jasper Chen
# Date: 9/20/26
# File: A4_Chen_Jasper_grade_book_lookup.py
#
# Description:
# Looks up a student in a grade book dictionary. If found,
# reports stats. If not found, offers to add the student.
# Uses: dictionaries, lists, sum(), len(), max(), sorted()
# =========================================================
# TODO: Create a dictionary with at least 3 students.
# Each value should be a list of at least 3 quiz scores.
gradebook = {
    "Bob": [88, 92, 79],
    "Ben": [90, 97, 95],
    "Cindy": [70, 85, 90]
}
name = input(" Enter the name of the student: ") # Get name: 

while (name.lower() != "done"):
    if name in gradebook: # check if name is a key in gradebook:
        scores = gradebook[name]
        # your Step 3 code goes here
        average = sum (scores) / len (scores) # Calculate avg score

        # Compute the highest score using max()
        highest = max(scores)

        # Count how many scores are strictly above the average., 
        # There's no built-in for this — use a loop and a counter.
        above_count = 0
        for s in scores:
            if s > average: # Above avg
                above_count = above_count + 1

        # Create a NEW list sorted highest-to-lowest.
        # Which function makes a new list instead of changing the original?
        sorted_scores = sorted(scores, reverse=True) # Sort scores

        # Print the full report — name, scores, average, highest,
        # above-average count, and the sorted list. Label everything clearly.
        # Tell the user the name wasn't found
        print (f"{name}: {scores}")
        print (f"{'\t'} Average: {average:.2f}")
        print (f"{'\t'} Highest score: {highest}")
        print (f"{'\t'} Above average count: {above_count}")
        print (f"{'\t'} Sorted (highest to lowest): {sorted_scores}")
    else:
        # Not found
        print (" This name doesn't exist\n ")
        # Ask if they'd like to add this student (Y/N)
        choice = input(" Add this student? Y or N? ")

        if choice.upper() == "Y":
            # ask for scores as one comma-separated line
            # Example: 70,85,90,78
            raw_scores = input ("Enter scores for the students, separated by commas ")
            
            # split raw_scores on commas, then convert each
            # piece to an int to build a real list of numbers
            scores = raw_scores.split(",")
            scores = [int(num) for num in scores]
            # add the new student to gradebook
            gradebook[name] = scores

            print(name, "added!") 
            # now produce the SAME report from Step 3 for this new student
            average = sum (scores) / len (scores)
            highest = max(scores)
            above_count = 0
            for s in scores:
                if s > average: # Above avg
                    above_count = above_count + 1   
            sorted_scores = sorted(scores, reverse=True)                    
            print (f"{name}: {scores}")
            print (f"{'\t'} Average: {average:.2f}")
            print (f"{'\t'} Highest score: {highest}")
            print (f"{'\t'} Above average count: {above_count}")
            print (f"{'\t'} Sorted (highest to lowest): {sorted_scores}")

    name = input(" Enter the name of the student: ") # Get name: 
print (" \n Program finished! Thank you!\n ")