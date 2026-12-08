import csv

assignments = []
bills = []


def load_data():
    """Load saved assignments and bills from CSV files."""
    try:
        with open("assignments.csv", "r") as file:
            assignments.extend(csv.DictReader(file))
    except FileNotFoundError:
        pass
    except OSError:
        print("Unable to load assignments.")

    try:
        with open("bills.csv", "r") as file:
            bills.extend(csv.DictReader(file))
    except FileNotFoundError:
        pass
    except OSError:
        print("Unable to load bills.")


def save_data():
    """Save assignments and bills to CSV files."""
    try:
        with open("assignments.csv", "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=[
                "name", "course", "date", "status"])
            writer.writeheader()
            writer.writerows(assignments)

        with open("bills.csv", "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=[
                "name", "amount", "date", "status"])
            writer.writeheader()
            writer.writerows(bills)

    except OSError:
        print("Unable to save information.")


def add_assignment():
    """Allow the user to add a new assignment."""
    name = input("Assignment name: ").strip()
    course = input("Class name: ").strip()
    date = input("Due date (MM/DD/YYYY): ").strip()

    if name == "" or course == "" or date == "":
        print("Please complete all fields.")
        return

    assignment = {
        "name": name,
        "course": course,
        "date": date,
        "status": "Incomplete"
    }

    assignments.append(assignment)
    save_data()
    print("Assignment added!")


def view_assignments():
    """Display all assignments and their status."""
    if len(assignments) == 0:
        print("No assignments found.")
    else:
        for i, assignment in enumerate(assignments, 1):
            print("\nAssignment", i)
            print("Name:", assignment["name"])
            print("Class:", assignment["course"])
            print("Due date:", assignment["date"])
            print("Status:", assignment["status"])


def add_bill():
    """Allow the user to add a new bill."""
    name = input("Bill name: ").strip()

    try:
        amount = float(input("Bill amount: $"))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    date = input("Due date (MM/DD/YYYY): ").strip()

    if name == "" or date == "":
        print("Please complete all fields.")
        return

    bill = {
        "name": name,
        "amount": amount,
        "date": date,
        "status": "Unpaid"
    }

    bills.append(bill)
    save_data()
    print("Bill added!")


def view_bills():
    """Display all bills and their payment status."""
    if len(bills) == 0:
        print("No bills found.")
    else:
        for i, bill in enumerate(bills, 1):
            print("\nBill", i)
            print("Name:", bill["name"])
            print("Amount: $", bill["amount"])
            print("Due date:", bill["date"])
            print("Status:", bill["status"])


def update_status():
    """Mark an assignment as completed or a bill as paid."""
    print("1. Complete an assignment")
    print("2. Mark a bill as paid")

    choice = input("Choose an option: ")

    if choice == "1":
        view_assignments()
        items = assignments
        status = "Completed"

    elif choice == "2":
        view_bills()
        items = bills
        status = "Paid"

    else:
        print("Invalid option.")
        return

    if len(items) == 0:
        return

    try:
        number = int(input("Enter item number: "))

        # Subtract one because list indexes start at zero.
        if 1 <= number <= len(items):
            items[number - 1]["status"] = status
            save_data()
            print("Status updated!")
        else:
            print("Invalid item number.")

    except ValueError:
        print("Please enter a valid number.")


def total_unpaid():
    """Calculate the total amount of unpaid bills."""
    total = 0

    for bill in bills:
        if bill["status"] == "Unpaid":
            total += float(bill["amount"])

    print(f"Total unpaid bills: ${total:.2f}")


# Load previously saved information.
load_data()

# Repeat the menu until the user chooses to exit.
while True:
    print("\nStudent Assignment and Bill Tracker")
    print("1. Add assignment")
    print("2. View assignments")
    print("3. Add bill")
    print("4. View bills")
    print("5. Update status")
    print("6. Calculate unpaid bills")
    print("7. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_assignment()

    elif choice == "2":
        view_assignments()

    elif choice == "3":
        add_bill()

    elif choice == "4":
        view_bills()

    elif choice == "5":
        update_status()

    elif choice == "6":
        total_unpaid()

    elif choice == "7":
        save_data()
        print("Thank you for using the tracker!")
        break

    else:
        print("Invalid option. Please try again.")
