STUDENT GRADE MANAGMENT SYSTEM

Module: KH4001ENG Engineering Programming and Applications
Name: JOURY RANY MOHAMED SABRY ABDELZAHER MOHAMED SHAHBA 
GitHub: JS2501293

ABOUT THIS PROJECT;

-This project is a python program to help a teacher to maintain students records. A teacher can store students, save grades, calculate average and letter grades for each student, sort students by average, save and read records from a text file.
-I built it in 10 milestones.This README is for milestone 10.

OBJECTIVES; 

-Object oriented programming : inheritance method overriding private data base class
-Make sure grades are numbers between 0 and 100
-Calculate averages Sort students by average Letter grades
-Write student information to text file, read it back, and not crash if the file is missing
-Unit test the code Keep it under version control ( Git and GitHub )
-Run the program on a Raspberry Pi

WHAT THE PROGRAM CAN DO;

-Store a student with a name, an ID and grades
-Keep grades private and only add them through a method that checks them
-Calculate the average and the letter grade (A is 90 and above, B is 80 and above, C is 70 and above, D is 60 and above, anything lower is F)
-Handle two types of student: undergraduate (with a major) and graduate (with a program title)
-Sort students from the lowest to the highest average
-Save students to a text file and read them back

REQUIREMENTS;

-Python 3 (only the standard library is used, so nothing extra has to be installed)
-Git, to download the project

FILES IN THIS REPOSITORY;

File:                      	Milestone:	                         What it contains:
hello.py	                   1 and 2	                           {The first Student class, and the first commit to GitHub}
Milestone 3.py               3	                                 {Private grades with get_grades and add_grades, plus calculate_average, calculate_grade and display_info}
Milestone 4.py	             4	                                 {UndergraduateStudent and GraduateStudent, which inherit from Student}
Milestone 5.py	             5	                                 {Creating a student from each class and adding three grades to each}
Milestone 6&7.py	           6 and 7	                           {grades_sort, save_students and read_students}
Milestone 8.py	             8	                                 {Unit tests}
Milestone 9 raspberry pi   	 9	                                 {The version I deployed on the Raspberry Pi}
README.md 	                 10	                                 {This documentation} 

CODE BREAKDOWN;

-Milestones 1 and 2: the Student class and the repository
  (The first Student class has a name, an ID and a grade. It has methods to get the name, the ID and the grade, a method to change the grade (set_grade), and display_info() to print the details. For milestone 2 I created this GitHub repository, added the files, committed and pushed)
 
-Milestone 3: private grades and calculations
  (In this version the grades are stored in a private list (__grades) so other code cannot change them directly.
   get_grades() returns a copy of the list.
   add_grades() adds grades and checks that each one is a number between 0 and 100.
   calculate_average() returns the average, or 0 if there are no grades.
   calculate_grade() turns the average into a letter grade.
   display_info() prints the name, ID, grades, average and letter grade).
 
-Milestone 4: inheritance
  (UndergraduateStudent and GraduateStudent both inherit from Student.
   UndergraduateStudent adds the attribute major.
   GraduateStudent adds the attribute program_title.
   Both override display_info() so each type of student prints its own information, including the extra attribute).

-Milestone 5: creating students
  (I've created one UndergraduateStudent (Joury Rany, Electrical) and one GraduateStudent (Jermeen Rany, software), added three grades to each, and displayed their information).

-Milestone 6: sorting
  (grades_sort(students) makes a copy of the list and sorts it from the lowest to the highest average using bubble sort. It also compares neighbouring students with calculate_average() and swaps them when they are in the wrong order. I use a copy so the original list is not changed).

-Milestone 7: saving and reading files
  (save_students(students, filename) writes one student per line. I use with open(...) so the file is always closed properly.
   read_students(filename) reads the file and rebuilds the student objects. If the file does not exist, it catches FileNotFoundError instead of crashing).
   //Each line in the file holds the type of student, the name, the ID, the major or program title, and the grades separated by commas, with | between the fields.

-Milestone 8: tests
  (The tests are written with Python's unittest).

-Milestone 9: Raspberry Pi
  (This is the version of the program that I deployed on the Raspberry Pi).


TESTING;

The tests are in Milestone 8.py. To run them:
python3 "Milestone 8.py"

The tests check that:
  (a student with the grades 80, 90 and 100 gets an average of 90
   invalid grades (-1, 101, "abc" and None) are rejected and nothing is stored
   the boundary grades 0 and 100 are accepted
   a student with no grades has an average of 0 and a grade of N/A
   a file with student information is read correctly (name, major, program title and averages)
   a missing file does not crash the program and gives an empty list
   students are sorted in the right order).

DEPLOYMENT ON THE RASPBERRY PI;
 Open a terminal on the Raspberry Pi  
 Download the project:
  (git clone https://github.com/JS2501293/Programming-Coursework.git)
 Go into the project folder:
  (cd Programming-Coursework)
 Run the Raspberry Pi version:
  (python3 "Milestone 9 raspberry pi")
Check that it works as expected by running it and looking at the output.
