# IS 3020 Final Project

## Student and Project Information

- Student name: Morgan Nicometi
- GitHub username: morgannicometi9
- Project title: Student Assignment and Bill Tracker
- Application purpose: To help students who work as well have a place to track assignments as well as bills more efficiently. 

## How to Run the Application

This application requires Python 3 and PyCharm. No additional packages are needed because the program uses Python's built-in CSV module. Open the project in PyCharm, select the main.py file, and click the green Run button. Once the program starts, enter a number from the menu to manage assignments and bills. The assignments.csv and bills.csv files will automatically be created when information is saved.

## Major Features

Major Features
- Add assignments with their name, class, and due date.
- View assignments and their completion status.
- Add bills with their name, amount, and due date.
- View bills and their payment status.
- Mark assignments as completed and bills as paid.
- Calculate the total amount of unpaid bills.
- Automatically save and load information using CSV files.
- Display a simple menu and handle invalid user input.

## Python Concepts Used

The application uses functions to organize tasks such as adding assignments, recording bills, and calculating unpaid expenses. Lists and dictionaries are used to store and organize user information. Conditional statements determine which action to perform based on the user's menu selection. Loops keep the menu running and display saved information. File persistence is used through CSV files to save and load data when the program is closed and reopened. Exception handling uses try/except statements to manage invalid inputs and file errors without crashing the program.

## Data Files

assignments.csv: Stores the assignment name, course name, due date, and completion status (Incomplete or Completed).

bills.csv: Stores the bill name, payment amount, due date, and payment status (Unpaid or Paid).

Both CSV files allow the application to save information and retrieve it when the program is reopened. The application does not use JSON files.

## Testing Summary

The major testing scenarios I tried were adding and viewing assignments and bills, updating completion and payment statuses, and calculating unpaid bills. Invalid inputs include incorrect menu selections, letters entered as bill amounts, and empty fields. File-related testing includes missing CSV files, unavailable files, and restarting the application to ensure saved information loads correctly.

## AI Use

I used ChatGPT to help improve my Python code once originally tried, organize functions, add input validation, improve error handling, and implement CSV saving and loading. AI also helped add meaningful comments and docstrings to make the program easier to understand. Through this assistance, I gained a better understanding of how Python functions, loops, dictionaries, and file handling work together!
