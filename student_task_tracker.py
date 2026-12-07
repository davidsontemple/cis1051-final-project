# CIS 1051 Final Project
# Student Task Tracker

# Store assignment information in separate lists
task_names = [] # task_names = ["Python Homework", "Math Assignment"]
task_deadlines = [] # task_deadlines = ["2026-12-05", "2026-12-12"] 
task_status = [] # task_status = ["No", "Yes"]
# Here, “No” indicates incomplete, while “Yes” indicates complete.
# task_names[0] refers to the name of the first task, and 
# task_deadlines[0] refers to the deadline for that task. 
################################################################
# Function 1: Add a new assignment
def add_task():

    print("\n--- Add New Assignment ---")

    name = input("Enter assignment name: ")
    # Enter assignment name: Python Homework (example) 
    deadline = input("Enter deadline (YYYY-MM-DD): ")
    # Enter deadline (YYYY-MM-DD): 2026-12-05 (example) 
    # append() is a function that adds new data to a list.
    task_names.append(name)
    task_deadlines.append(deadline)
    task_status.append("No") # “No” indicates that the task is incomplete. 

    print("Assignment added successfully!")
################################################################
# Function 2: View all assignments
def view_tasks():

    print("\n--- All Assignments ---")

    if len(task_names) == 0: # len(): Checks how many elements are in a list.

        print("There are no assignments yet.")
        # There are no tasks (len = 0).

    else: # When there is at least one task.

        for i in range(len(task_names)): # i always starts at 0. 
            # If there are 3 tasks, i takes the values 0, 1, and 2. 

            print("\nAssignment Number:", i + 1)
            print("Name:", task_names[i])
            print("Deadline:", task_deadlines[i])
            print("Completed:", task_status[i])

##################################################################
# Function 3: Mark an assignment as completed
# Changes the task selected by the user to completed status. 
def complete_task():

    print("\n--- Mark Assignment as Completed ---")

    if len(task_names) == 0: # Check whether there are any tasks.

        print("There are no assignments to update.")

    else:

        for i in range(len(task_names)):

            print("\nAssignment Number:", i + 1)
            print("Name:", task_names[i])
            print("Deadline:", task_deadlines[i])
            print("Completed:", task_status[i])

        number = int(input("\nEnter assignment number: "))
        # Task 1 (0), Task 2 (1), Task 3 (2), ...

        if number >= 1 and number <= len(task_names):

            task_status[number - 1] = "Yes" # Because number was originally set to i + 1. 
            # Since list indices start at 0, subtract 1.
            # 1 was added to i for convenience. 
            # In other words, if number is 1, the actual index is 0 = number - 1. 

            print("Assignment marked as completed!")

        else: # If the task number is invalid.

            print("Invalid assignment number.")

###################################################################
# Function 4: View incomplete assignments
def view_incomplete(): # This function displays tasks that have not yet been completed. 

    print("\n--- Incomplete Assignments ---")

    count = 0 # Initialize the count value. 

    for i in range(len(task_names)):

        if task_status[i] == "No":

            print("\nName:", task_names[i])
            print("Deadline:", task_deadlines[i])

            count = count + 1 # The process of counting the tasks whose status is still “No.” 
            # If there are 3 incomplete tasks, the final count will be 3.

    if count == 0: # This means that all tasks have a status of “Yes” (“Yes” indicates that a task is completed).

        print("There are no incomplete assignments.")

###################################################################
# Function 5: View completed assignments
def view_completed(): # This function displays completed tasks.

    print("\n--- Completed Assignments ---")

    count = 0 # Initialize the count value. 

    for i in range(len(task_names)):

        if task_status[i] == "Yes": # If the completion status of the current task being checked is "Yes" (completed), display that task.

            print("\nName:", task_names[i])
            print("Deadline:", task_deadlines[i])

            count = count + 1 # The process of counting the tasks whose status is “Yes.” 
            # If there are 3 completed tasks, the final count will be 3. 

    if count == 0: # This means that all tasks have a status of “No” (“No” indicates that a task is incomplete).

        print("There are no completed assignments.")


# Function 6: Display assignment summary
def show_summary():

    print("\n--- Assignment Summary ---")

    total = len(task_names) # total is the length of the list containing the task names. 
    completed = 0
    incomplete = 0

    for i in range(len(task_names)):

        if task_status[i] == "Yes": # If the task status is “Yes” (completed). 

            completed = completed + 1 # Counting the number of completed tasks. 

        else: # If the task status is not “Yes” (completed). 

            incomplete = incomplete + 1 # Counting the number of incomplete tasks. 

    print("Total Assignments:", total)
    print("Completed Assignments:", completed)
    print("Incomplete Assignments:", incomplete)


# Function 7: Save assignments to a file
def save_tasks(): # Save the task information to a text file. 

    file = open("assignments.txt", "w") # When a file is opened in "w" mode, its existing content is erased and replaced with new content.

    for i in range(len(task_names)): # Repeat the process for the total number of tasks and save all task information to the file.
        # write() is a function that writes text to a file.
        file.write(
            task_names[i] + "|" +
            task_deadlines[i] + "|" +
            task_status[i] + "\n"
        ) # \n is a newline character, used to save the next task on a new line. 

    file.close() # Close the file. 

    print("Assignments saved successfully!") # Notify the user that the save operation has been completed. 


# Function 8: Load previously saved assignments
# This function retrieves the task information that was previously saved in the file. 
def load_tasks():

    file = open("assignments.txt", "r")

    for line in file:

        information = line.strip().split("|") # Split the contents of the line using “|” as the delimiter and convert them into a list.
        # strip() removes unnecessary whitespace and newline characters from both ends of a string. 
        # information is in the form of a single list. 

        if len(information) == 3: # Task name, date, and completion status (a total of three pieces of information). 

            task_names.append(information[0]) # The first element in the list.
            task_deadlines.append(information[1]) # The second element in the list. 
            task_status.append(information[2]) # The third element in the list.
            # append adds the information (content) inside the parentheses to the list on the left side of the dot (.). 

    file.close() 

    print("Previous assignments loaded successfully!") 


# Main Program

load_tasks() # Load the previously saved task information. 

choice = "" # This variable stores the menu number selected by the user.
# For example, if the user selects option 3, it becomes: choice = "3". 

while choice != "8": # Keep repeating until the user selects 8. != means “not equal to.” 

    print("\n==============================")
    print("      STUDENT TASK TRACKER")
    print("==============================")

    print("1. Add New Assignment")
    print("2. View All Assignments")
    print("3. Mark Assignment as Completed")
    print("4. View Incomplete Assignments")
    print("5. View Completed Assignments")
    print("6. View Assignment Summary")
    print("7. Save Assignments")
    print("8. Exit")

    choice = input("\nEnter your choice (1-8): ") 


    if choice == "1": 
        # The two functions are executed in sequence. 
        add_task() # 
        save_tasks() # 


    elif choice == "2": # 

        view_tasks() #  


    elif choice == "3": # 

        complete_task() # 
        save_tasks() # 
        # For example, if a status changes from "No" to "Yes," the change is also reflected in the file.

    elif choice == "4": # 

        view_incomplete() # 


    elif choice == "5": # 

        view_completed() # 


    elif choice == "6": # 

        show_summary() # Displays the total number of tasks, completed tasks, and incomplete tasks.


    elif choice == "7": #  

        save_tasks() #    


    elif choice == "8":

        save_tasks() #  

        print("Thank you for using Student Task Tracker!")
        print("Goodbye!")


    else: # If the user enters a value other than 1 through 8, an "Invalid choice" message is displayed. 

          # 

        print("Invalid choice. Please enter a number from 1 to 8.") 
