# Grade Calculator with Repeated Execution and Formatted Output

while True:
    # Ask for student's name
    name = input("\nEnter student's name (or type 'Exit' to quit): ")
    
    # Check if the user wants to exit
    if name.strip().lower() == "exit":
        print("Exiting the program. Goodbye!")
        break

    # Ask for 3 subject marks
    try:
        mark1 = float(input("Enter mark for Subject 1: "))
        mark2 = float(input("Enter mark for Subject 2: "))
        mark3 = float(input("Enter mark for Subject 3: "))
    except ValueError:
        print("Invalid input! Please enter numbers only.")
        continue  # Go back to start of loop

    # Calculate average
    average = (mark1 + mark2 + mark3) / 3

    # Determine grade and status
    if average >= 75:
        grade = "A"
        status = "Pass"
    elif average >= 60:
        grade = "B"
        status = "Pass"
    elif average >= 40:
        grade = "C"
        status = "Pass"
    else:
        grade = "F"
        status = "Fail"

    # Print clean formatted output
    print("\n" + "-"*30)
    print(f"Name   : {name}")
    print(f"Average: {average:.2f}")
    print(f"Grade  : {grade}")
    print("-"*30)