# Student Task Tracker

CIS 1051 – Final Project 
Created by: David Son  
Year: 2026

## 1. About the Project

Student Task Tracker is a Python program I created to help students keep track of their school assignments and deadlines.

As a student, I sometimes have multiple assignments to work on, and it can be difficult to remember which ones are finished and which ones are still due. 
I wanted to create something simple that could help organize assignments and make it easier to keep track of my progress.

With this program, users can add assignments, check their deadlines, mark assignments as completed, and see how many assignments they still need to finish.

I also added a feature that saves assignment information to a text file, so users can access their saved assignments the next time they run the program.

## 2. Main Features

Here are the main things users can do with my program:

1. Add New Assignment: Enter a new assignment name and its deadline.
2. View All Assignments: See all assignments, including their deadlines and completion status.
3. Mark as Completed: Select an assignment and change its status from incomplete to completed.
4. View Incomplete Assignments: See only the assignments that are not finished yet.
5. View Completed Assignments: Check which assignments have already been completed.
6. View Assignment Summary: See the total number of assignments and how many are completed or incomplete.
7. Save Assignments: Save assignment information in a text file called `assignments.txt`.
8. Load Previous Assignments: Automatically load previously saved assignments when the program starts.

## 3. Python Concepts Used

While building this project, I used several Python concepts that we learned in class.

- Lists: I used three separate lists to store assignment names, deadlines, and completion statuses.
- Functions: I created different functions for each feature to keep the code organized.
- For Loops: I used for loops to go through the lists and display assignment information.
- While Loops: I used a while loop to keep the main menu running until the user decides to exit.
- If, Elif, and Else Statements: These help the program decide which function to run based on the user's selection.
- List Indexing: I used list indexes to access and update specific assignments.
- File Handling: I used file operations to save assignment information and load it again later.
- String Methods: I used `strip()` and `split()` to organize information when reading from the text file.

## 4. How to Run the Program

To run the program, follow these steps:

1. Make sure Python is installed on your computer.
2. Download or clone this GitHub repository.
3. Make sure the Python file and `assignments.txt` are in the same folder.
4. If this is your first time running the program and `assignments.txt` does not exist, create an empty text file with that name.
5. Open a terminal in the project folder.
6. Run the following command:

```bash
python student_task_tracker.py
```

After running the program, a menu with eight options will appear. Enter a number from 1 to 8 to choose what you want to do.

## 5. Challenges I Faced

One of the things I found confusing at first was how list indexes work in Python.

In Python, list indexes start at zero, but users usually enter assignment numbers starting at one. 
For example, if a user selects assignment number 1, its actual list index is 0.

I had to figure out how to connect these two numbering systems. 
I solved this by using `number - 1` when updating an assignment's status.

Another part that took some time to understand was file handling. 
I wanted the program to save assignments even after it was closed, 
so I had to learn how to write information to a text file and read it back when the program starts.

I used methods like `write()`, `strip()`, and `split()` to make this work.

I also had to be careful when working with the three separate lists because the assignment name, deadline, and status all needed to match correctly.

These parts took some extra thought, but working through them helped me understand how the different parts of Python work together.

## 6. What I Learned

This project helped me get more comfortable with Python and understand how to use different concepts together instead of just practicing them separately.

I learned how to organize a program using functions, work with lists, use loops and conditional statements, and save information using text files.

I also realized that creating a program takes more than just writing code. 
I had to think about how users would interact with it and how to make sure the different features worked together correctly.

Overall, I enjoyed working on this project because I was able to create something practical using what I learned in class.

## 7. Future Improvements

If I had more time, there are a few things I would like to add.

For example, I would like to add an option to delete assignments, improve input validation, and make it easier to manage deadlines.

I would also like to create a graphical user interface (GUI) so users can interact with the program without having to use a terminal.

## 8. Project Video

Video Demonstration:

https://drive.google.com/file/d/1f1oGoH7RoxObi2GEJZuxsz8NYPM985hR/view?usp=sharing

In my Zoom video, I walk through my code, explain the main features of the program, and talk about some of the challenges I faced while working on this project.

Thank you for checking out my project!
