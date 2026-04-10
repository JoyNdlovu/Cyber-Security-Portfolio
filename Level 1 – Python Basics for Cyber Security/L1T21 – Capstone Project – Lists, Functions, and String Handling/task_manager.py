"""
This is a module docstring. A module docstring is used to provide a
clear and concise description of the module's purpose, functionality,
and usage.

● Use the following username and password to access the admin rights 

    username: admin
    password: password

● Ensure you open the whole folder for this task in VS Code otherwise
the program will look in your root directory for the text files.

NOTE: After refactoring this module, refactor this docstring to properly
      reflect the purpose of this module.

NOTE: After refactoring this module, refactor all comments to properly
      reflect the purpose of the code they describe.

"""

#=====importing libraries===========
import os
from datetime import datetime

DATETIME_STRING_FORMAT = "%Y-%m-%d"
DISPLAY_DATE_FORMAT = "%d %b %Y" # Format for displaying date

# Q2 Solution
def save_tasks(task_list):
    """This function saves all tasks back to tasks.txt."""
    with open("tasks.txt", "w", encoding="utf-8") as task_file:
        task_list_to_write = []
        for task in task_list:
            str_attrs = [
                task['username'],
                task['title'],
                task['description'],
                task['due_date'].strftime(DATETIME_STRING_FORMAT),
                task['assigned_date'].strftime(DATETIME_STRING_FORMAT),
                "Yes" if task['completed'] else "No"
            ]
            task_list_to_write.append(";".join(str_attrs))
        task_file.write("\n".join(task_list_to_write))

# Q2 Solution
def save_users(username_password):
    """This function saves all users back to user.txt."""
    with open("user.txt", "w", encoding="utf-8") as out_file:
        user_data = []
        for username, password in username_password.items():
            user_data.append(f"{username};{password}")
        out_file.write("\n".join(user_data))

# Q2 Solution
def display_task(task, task_number=None):
    """This function shows one task in a readable format."""
    completed_value = "Yes" if task['completed'] else "No"
    number_line = ""
    if task_number is not None:
        number_line = f"Task Number: \t {task_number}\n"

    display = (
        "_____________________________________________________________\n"
        f"{number_line}"
        f"Task: \t\t {task['title']}\n"
        f"Assigned to: \t {task['username']}\n"
        f"Date Assigned: \t {task['assigned_date'].strftime(DISPLAY_DATE_FORMAT)}\n"
        f"Due Date: \t {task['due_date'].strftime(DISPLAY_DATE_FORMAT)}\n"
        f"Task Complete? \t {completed_value}\n"
        f"Task Description: \n {task['description']}\n"
        "_____________________________________________________________"
    )
    print(display)

# Q2 Solution
def reg_user(username_password):
    """This function is for registering a new user."""
    while True:
        new_username = input("New Username: ").strip()

        # Q3 Solution
        # check if the username does not already exist.
        if new_username in username_password:
            print("That username already exists. Please enter a different username.")
            continue

        new_password = input("New Password: ")
        confirm_password = input("Confirm Password: ")

        if new_password == confirm_password:
            print("New user added")
            username_password[new_username] = new_password
            save_users(username_password)
            break
        else:
            print("Passwords do no match")

# Q2 Solution
def add_task(username_password, task_list):
    """This function is for adding a new task."""
    task_username = input("Name of person assigned to task: ").strip()
    if task_username not in username_password:
        print("User does not exist. Please enter a valid username")
        return

    task_title = input("Title of Task: ")
    task_description = input("Description of Task: ")

    while True:
        try:
            task_due_date = input("Due date of task (YYYY-MM-DD): ")
            due_date_time = datetime.strptime(task_due_date, DATETIME_STRING_FORMAT)
            break
        except ValueError:
            print("Invalid datetime format. Please use the format specified")

    current_date = datetime.today()
    new_task = {
        "username": task_username,
        "title": task_title,
        "description": task_description,
        "due_date": due_date_time,
        "assigned_date": current_date,
        "completed": False
    }

    task_list.append(new_task)
    save_tasks(task_list)
    print("Task successfully added.")

# Q2 Solution
def view_all(task_list):
    """This function is for viewing all tasks."""
    for task in task_list:
        display_task(task)

# Q4 Solution
def view_mine(task_list, current_user, username_password):
    """This function is for viewing and editing the current user's tasks."""
    my_tasks = []

    for task in task_list:
        if task['username'] == current_user:
            my_tasks.append(task)

    if len(my_tasks) == 0:
        print("You have no tasks assigned to you.")
        return

    for index, task in enumerate(my_tasks, start=1):
        display_task(task, index)

    while True:
        try:
            task_choice = int(input("Enter a task number or -1 to return to menu: "))
            break
        except ValueError:
            print("Please enter a valid number.")

    if task_choice == -1:
        return

    if task_choice < 1 or task_choice > len(my_tasks):
        print("Invalid task number.")
        return

    selected_task = my_tasks[task_choice - 1]

    action = input(
        "Enter 'c' to mark as complete or 'e' to edit task: "
    ).lower()

    if action == 'c':
        selected_task['completed'] = True
        save_tasks(task_list)
        print("Task marked as complete.")

    elif action == 'e':
        if selected_task['completed']:
            print("Completed tasks cannot be edited.")
            return

        edit_option = input(
            "Enter 'u' to edit username or 'd' to edit due date: "
        ).lower()

        if edit_option == 'u':
            new_username = input("Enter new username: ").strip()
            if new_username not in username_password:
                print("User does not exist. Please enter a valid username")
                return
            selected_task['username'] = new_username
            save_tasks(task_list)
            print("Task username updated.")

        elif edit_option == 'd':
            while True:
                try:
                    new_due_date = input("Enter new due date (YYYY-MM-DD): ")
                    selected_task['due_date'] = datetime.strptime(
                        new_due_date, DATETIME_STRING_FORMAT
                    )
                    save_tasks(task_list)
                    print("Task due date updated.")
                    break
                except ValueError:
                    print("Invalid datetime format. Please use the format specified")
        else:
            print("Invalid edit option.")
    else:
        print("Invalid option.")

# Q5 and Q6 Solution
def generate_reports(task_list, username_password):
    """This function is for generating the task and user reports."""
    total_tasks = len(task_list)
    completed_tasks = 0
    uncompleted_tasks = 0
    overdue_tasks = 0
    today = datetime.today()

    for task in task_list:
        if task['completed']:
            completed_tasks += 1
        else:
            uncompleted_tasks += 1
            if task['due_date'] < today:
                overdue_tasks += 1

    if total_tasks == 0:
        incomplete_percent = 0
        overdue_percent = 0
    else:
        incomplete_percent = (uncompleted_tasks / total_tasks) * 100
        overdue_percent = (overdue_tasks / total_tasks) * 100

    with open("task_overview.txt", "w", encoding="utf-8") as task_overview:
        task_overview.write("Task Overview\n")
        task_overview.write("-" * 40 + "\n")
        task_overview.write(f"Total tasks: {total_tasks}\n")
        task_overview.write(f"Completed tasks: {completed_tasks}\n")
        task_overview.write(f"Uncompleted tasks: {uncompleted_tasks}\n")
        task_overview.write(f"Overdue tasks: {overdue_tasks}\n")
        task_overview.write(f"Percentage incomplete: {incomplete_percent:.2f}%\n")
        task_overview.write(f"Percentage overdue: {overdue_percent:.2f}%\n")

    total_users = len(username_password)

    with open("user_overview.txt", "w", encoding="utf-8") as user_overview:
        user_overview.write("User Overview\n")
        user_overview.write("-" * 40 + "\n")
        user_overview.write(f"Total users: {total_users}\n")
        user_overview.write(f"Total tasks: {total_tasks}\n\n")

        for username in username_password:
            user_tasks = 0
            user_completed = 0
            user_uncompleted = 0
            user_overdue = 0

            for task in task_list:
                if task['username'] == username:
                    user_tasks += 1
                    if task['completed']:
                        user_completed += 1
                    else:
                        user_uncompleted += 1
                        if task['due_date'] < today:
                            user_overdue += 1

            if total_tasks == 0:
                user_task_percent = 0
            else:
                user_task_percent = (user_tasks / total_tasks) * 100

            if user_tasks == 0:
                user_completed_percent = 0
                user_uncompleted_percent = 0
                user_overdue_percent = 0
            else:
                user_completed_percent = (user_completed / user_tasks) * 100
                user_uncompleted_percent = (user_uncompleted / user_tasks) * 100
                user_overdue_percent = (user_overdue / user_tasks) * 100

            user_overview.write(f"User: {username}\n")
            user_overview.write(f"Tasks assigned: {user_tasks}\n")
            user_overview.write(f"Percentage of total tasks: {user_task_percent:.2f}%\n")
            user_overview.write(f"Percentage completed: {user_completed_percent:.2f}%\n")
            user_overview.write(f"Percentage uncompleted: {user_uncompleted_percent:.2f}%\n")
            user_overview.write(f"Percentage overdue: {user_overdue_percent:.2f}%\n")
            user_overview.write("-" * 40 + "\n")

    print("Reports generated successfully.")

# Q7 Solution
def display_statistics(task_list, username_password):
    """This function is for displaying report statistics on screen."""
    if not os.path.exists("task_overview.txt") or not os.path.exists("user_overview.txt"):
        generate_reports(task_list, username_password)

    print("\nTask Overview")
    print("-" * 40)
    with open("task_overview.txt", "r", encoding="utf-8") as task_overview:
        print(task_overview.read())

    print("User Overview")
    print("-" * 40)
    with open("user_overview.txt", "r", encoding="utf-8") as user_overview:
        print(user_overview.read())

# Create tasks.txt if it doesn't exist
if not os.path.exists("tasks.txt"):
    with open("tasks.txt", "w", encoding="utf-8") as default_file:
        pass

with open("tasks.txt", 'r', encoding="utf-8") as task_file:
    task_data = task_file.read().split("\n")
    task_data = [task for task in task_data if task != ""]

task_list = []
for task in task_data:
    current_task = {}

    # Split by semicolon and manually add each component
    task_components = task.split(";")
    current_task['username'] = task_components[0]
    current_task['title'] = task_components[1]
    current_task['description'] = task_components[2]
    current_task['due_date'] = datetime.strptime(task_components[3], DATETIME_STRING_FORMAT)
    current_task['assigned_date'] = datetime.strptime(task_components[4], DATETIME_STRING_FORMAT)
    current_task['completed'] = task_components[5] == "Yes"

    task_list.append(current_task)

#====Login Section====
# This code reads usernames and password from the user.txt file to
# allow a user to login.

# If no user.txt file, write one with a default account
if not os.path.exists("user.txt"):
    with open("user.txt", "w", encoding="utf-8") as default_file:
        default_file.write("admin;password")

# Read in user_data
with open("user.txt", 'r', encoding="utf-8") as user_file:
    user_data = user_file.read().split("\n")

# Convert to a dictionary
username_password = {}
for user in user_data:
    if user.strip() == "":
        continue
    username, password = user.split(';')
    username_password[username] = password

while True:
    print("LOGIN")
    current_user = input("Username: ")
    current_pass = input("Password: ")
    if current_user not in username_password:
        print("User does not exist")
        continue
    if username_password[current_user] != current_pass:
        print("Wrong password")
        continue
    print("Login Successful!")
    break

#====Main Menu Section====
while True:
    # presenting the menu to the user and
    # making sure that the user input is converted to lower case.
    print()

    if current_user == 'admin':
        menu = input("Select one of the following Options below:\n"
                     "r - Registering a user\n"
                     "a - Adding a task\n"
                     "va - View all tasks\n"
                     "vm - View my task\n"
                     "gr - Generate reports\n"
                     "ds - Display statistics\n"
                     "e - Exit\n"
                     ": ").lower()
    else:
        menu = input("Select one of the following Options below:\n"
                     "a - Adding a task\n"
                     "va - View all tasks\n"
                     "vm - View my task\n"
                     "e - Exit\n"
                     ": ").lower()

    # Add a new user to the user.txt file
    if menu == 'r':
        if current_user == 'admin':
            reg_user(username_password)
        else:
            print("Only the admin can register users.")

    # Allow a user to add a new task to task.txt file
    elif menu == 'a':
        add_task(username_password, task_list)

    # Reads the task from task.txt file and prints to the console
    elif menu == 'va':
        view_all(task_list)

    # Reads the task from task.txt file and prints the current user's tasks
    elif menu == 'vm':
        view_mine(task_list, current_user, username_password)

    # Q5 Solution
    # Option to generate both reports.
    elif menu == 'gr':
        if current_user == 'admin':
            generate_reports(task_list, username_password)
        else:
            print("Only the admin can generate reports.")

    # Q7 Solution
    # For showing the report statistics.
    elif menu == 'ds':
        if current_user == 'admin':
            display_statistics(task_list, username_password)
        else:
            print("Only the admin can display statistics.")

    elif menu == 'e':
        print('Goodbye!!!')
        break

    else:
        print("You have made a wrong choice, Please Try again")
