In this project I built on top of the previous one but added the following:
* Enhanced file operation by adding write access in addition to read
* Protected program and functions from user input error by adding exception handling and assertion
* Enhanced game simulation by simulating multiple rounds based on user input

When should code raise an exception, and when should it use an assertion?

Generally, we use exception to check external factors such as user inputs,
existence of certain files, etc.  We use assertion to check factors internal
to the program.  For example, if we expect our list should always be empty
at the start of a loop, we can add an assert statement there.  If we want
to check that a user input is a valid number, we should use exception handling.
