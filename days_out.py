# Student Name: amaney ibrahim
# Course Number: CMP 131
# Week Number: 10
# Lab Number: 01
# Assignment Title: Employee Absences
# Date: November 26, 2026


# Gets and returns the number of employees
def get_number_of_employees():
    employees = int(input("Enter the number of employees: "))

    # Validate the number of employees
    while employees < 1:
        print("Invalid number. There must be at least one employee.")
        employees = int(input("Enter the number of employees: "))

    return employees


# Gets and returns the total number of days absent
def get_total_days_absent(employees):
    total = 0

    # Ask for the number of days each employee missed
    for employee in range(1, employees + 1):
        print("Employee", employee)
        days = int(input("Enter the number of days absent: "))

        # Validate the number of days absent
        while days < 0:
            print("Invalid number. Days cannot be negative.")
            days = int(input("Enter the number of days absent: "))

        # Add the days absent to the accumulator
        total = total + days

    return total


# Calculates and returns the average days absent
def calculate_average_days_absent(employees, total):
    average = total / employees
    return average


# Main function
def main():
    print("============== ~ EMPLOYEE ABSENCE CALCULATOR ~ ==============")
    print()

    # Call the functions and store returned values
    employees = get_number_of_employees()
    total = get_total_days_absent(employees)
    average = calculate_average_days_absent(employees, total)

    # Display the final summary
    print()
    print("============== ~ EMPLOYEE ABSENCE SUMMARY ~ ============== ")
    print("Number of employees:", employees)
    print("Total days absent:", total)
    print("Average days per employee:", format(average, ".2f"))


# Start the program
main()