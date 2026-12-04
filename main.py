from developer import Developer
from employee import Employee
from manager import Manager


employees = [
    Employee("EMP001", "Ahmad", 200000),
    Manager("MGR001", "Fatima", 300000, "HR"),
    Developer("DEV001","Ibrahim", 250000, "Python")

]


for person in employees:
    print(f"Bonus: {person.calculate_bonus()}")
    print(f"Employee Information: {person.display_info()}")

employees =[]

def add_employee():
    employee_id = input("Enter your ID")
    employee_name = input("Enter your Name")
    try:
        employee_salary = int(input("Enter your Salary: "))
        new_employee = Employee(employee_id, employee_name, employee_salary)

    # 2. EXCEPT: Only runs if an error happened inside 'try'
    except ValueError:
        print("Invalid salary. Please enter a valid positive whole number.")

    new_employee = Employee(employee_id, employee_name, employee_salary)

    # 3. Task 2: Add the object to the end of the employees list
    employees.append(new_employee)
    print(f"Employee {employee_name} added successfully!")



def view_employees():
    # 1. Check whether the employees list is empty
    if not employees:
        # 2. If it is empty, display the message
        print("No employees found.")
    else:
        # 3. Otherwise, loop through the list
        for person in employees:
            # 4. Display each employee's information using display_info()
            print(person.display_info())


def search_employee():
    # 1. Ask the user to enter an employee ID
    search_id = input("Enter the employee ID to search: ")

    # 2. Loop through the employees list
    for person in employees:
        # 3. Compare the entered ID with each employee's employee_id
        if person.employee_id == search_id:
            # 4. If a match is found, display the employee's information
            print(person.display_info())
            return  # Exit the function immediately once found

    # 5. If the loop finishes with no match, display Employee not found
    print("Employee not found.")


def update_employee():
    # 1. Ask for the employee ID
        search_id = input("Enter the employee ID to update: ")

    # 2. Loop through employees
        for person in employees:
        # 3. Check whether the ID matches
            if person.employee_id == search_id:
            # 4. Ask the user what they want to update
                choice = input("What do you want to update (name/salary)? ").strip().lower()

            # 5. Update the selected attribute & 6. Display a success message
            if choice == "name":
                new_name = input("Enter new name: ")
                person.name = new_name
                print("Employee name updated successfully!")

            elif choice == "salary":
                try:
                    new_salary = int(input("Enter new salary: "))
                    person.set_salary(new_salary)
                    print("Employee salary updated successfully!")
                except ValueError:
                    print("Invalid salary. Please enter a valid positive number.")

            else:
                print("Invalid choice. Please choose 'name' or 'salary'.")

            return  # Exit function after handling the matched employee

    # 7. If no employee matches, display Employee not found
        print("Employee not found.")




def delete_employee():
    # 1. Ask for the employee ID
    search_id = input("Enter the employee ID to delete: ")

    # 2. Search through the employees list
    for person in employees:
        if person.employee_id == search_id:
            # 3. Remove that employee from the list
            employees.remove(person)
            # 4. Display a successful deletion message
            print(f"Employee {person.name} (ID: {search_id}) deleted successfully!")
            return  # Exit immediately after removing to avoid modifying a list while looping

    # 5. If no match is found, display Employee not found
    print("Employee not found.")





def main():
    # 1. Use a while loop to keep the application running
    while True:
        # 2. Display the menu
        print("\n--- Employee Management System ---")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Exit")

        # 3. Ask the user to enter a choice
        choice = input("Enter your choice (1-6): ").strip()

        # 4. Use if, elif, and else to call the appropriate functions
        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            search_employee()
        elif choice == "4":
            update_employee()
        elif choice == "5":
            delete_employee()
        # 5. Option 6 displays a goodbye message and breaks out of the loop
        elif choice == "6":
            print("Goodbye! Exiting Employee Management System.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


# Run the program
if __name__ == "__main__":
    main()









import csv
import os

def save_employees():
    # Ensure the 'data' folder exists so open() doesn't fail if the folder isn't created yet
    os.makedirs("data", exist_ok=True)

    # 4. Five standard column headers covering all three roles
    fieldnames = ["employee_id", "name", "salary", "role", "extra"]

    # 2 & 3. Open data/employees.csv in write mode with utf-8 and newline=""
    with open("data/employees.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        # 5. Write the header row
        writer.writeheader()

        # 6. Loop through the employees list and check each object's class
        for person in employees:
            if isinstance(person, Manager):
                role = "Manager"
                extra = person.department
            elif isinstance(person, Developer):
                role = "Developer"
                extra = person.programming_language  # Adjust if your Developer attribute has a different name
            else:
                role = "Employee"
                extra = ""

            writer.writerow({
                "employee_id": person.employee_id,
                "name": person.name,
                "salary": person.get_salary(),
                "role": role,
                "extra": extra
            })

    print("Employees saved successfully to data/employees.csv!")





import csv

def load_employees():
    # 1. Open data/employees.csv in read mode
    with open("data/employees.csv", "r", encoding="utf-8", newline="") as file:
        # 2. Use csv.DictReader(file)
        reader = csv.DictReader(file)

        # 3. Loop through each row
        for row in reader:
            # 4. Inspect row["role"]
            if row["role"] == "Manager":
                pass
            elif row["role"] == "Developer":
                pass
            else:
                pass




import csv

def load_employees():
    # Clear the existing employees list to avoid duplicates
    employees.clear()

    try:
        with open("data/employees.csv", "r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                employee_id = row["employee_id"]
                name = row["name"]
                # Convert salary from CSV string back to a number
                salary = int(float(row["salary"]))
                role = row["role"]

                if role == "Manager":
                    person = Manager(employee_id, name, salary, row["extra"])
                elif role == "Developer":
                    person = Developer(employee_id, name, salary, row["extra"])
                else:
                    person = Employee(employee_id, name, salary)

                employees.append(person)

    except FileNotFoundError:
        # Runs cleanly if data/employees.csv hasn't been created yet
        pass



def main():
    # 1. Load existing employee records before displaying the menu
    load_employees()

    # 2. Display the application menu in a loop
    while True:
        print("\n--- Employee Management System ---")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        # 3. Allow users to add, view, search, update, or delete employees
        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            search_employee()
        elif choice == "4":
            update_employee()
        elif choice == "5":
            delete_employee()
        elif choice == "6":
            save_employees()  # Saves changes before closing
            print("Goodbye! Exiting Employee Management System.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()

def add_employee():
    employee_id = input("Enter employee ID: ").strip()

    # Check if the employee ID already exists
    for emp in employees:
        if emp.employee_id == employee_id:
            print(f"Error: Employee ID '{employee_id}' already exists. Registration cancelled.")
            return

    # Restore original Employee fields
    name = input("Enter employee name: ").strip()
    salary = float(input("Enter salary: ").strip())

    new_employee = Employee(employee_id, name, salary)
    employees.append(new_employee)
    print(f"Employee '{name}' (ID: {employee_id}) added successfully.")
