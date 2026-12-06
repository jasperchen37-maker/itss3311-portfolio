This is a student grade lookup project I did for ITSS 3311

Run this python file in Visual Studio Code
When prompted, enter student name
Program will search records for that studnet
If found, it will display student score, sorted score
average score, highest score and above average count
If not found, it asks you to enter the score for this student
It then display the same set of score information and add 
the student to the records.  Next time the same student name
is used, it will find the records.  It keep asking you for
more student until the name given is "done".

Why does it matter whether a function changes the original data or works on a copy?

Whether a function changes the original data or works on a copy depends on if you intend the
change to the data limited within that function or be carried over to other part of the program.
If you intends the change of data be limited to within the function, that function should always
work on its own copy of data.  Any change of data happens to the copy, but not to the original.  
This ensures that other part of the program is not affected.  On the other hand, if your intention
is to use the data after change for the rest of the program, the function should change the original
data
