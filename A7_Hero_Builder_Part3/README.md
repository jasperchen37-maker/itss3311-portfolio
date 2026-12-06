In this project I built on top of the previous Hero Builder game
Run this python file in Visual Studio Code
It will prompt for your name and check your answer consists only
letters and spaces.  It will ask for current level and rounds you
play and make sure these are valid numbers.  Once entered, it will
run simulation of specified rounds using random number generator.


When should code raise an exception, and when should it use an assertion?

Generally, we use exception to check external factors such as user inputs,
existence of certain files, etc.  We use assertion to check factors internal
to the program.  For example, if we expect our list should always be empty
at the start of a loop, we can add an assert statement there.  If we want
to check that a user input is a valid number, we should use exception handling.
