This is a project I did for ITSS 3311 course
in which I practiced the following:
* Look up a dictionary using student name as key, and add entry to it if look-up is unsuccessful
* Go through a list and processing its members
* Sorting list into a separate sorted list, without changing the order of the original one

Why does it matter whether a function changes the original data or works on a copy?

Whether a function changes the original data or works on a copy depends on if you intend the
change to the data limited within that function or be carried over to other part of the program.
If you intends the change of data be limited to within the function, that function should always
work on its own copy of data.  Any change of data happens to the copy, but not to the original.  
This ensures that other part of the program is not affected.  On the other hand, if your intention
is to use the data after change for the rest of the program, the function should change the original
data
