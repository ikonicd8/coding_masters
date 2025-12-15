print ("hello world\n")

def calculator():
    print ("This is a basic calculator\n")

    print ("Select operation\n"
    "1 - Addition\n"
    "2 - Subtraction \n" 
    "3 - Multiplication \n"
    "4 - Division\n" \
    "Q - Quit\n"
    )

    print ("Enter your choice...")

    user_choice = input ("Input Selection: ").strip().upper()
    if user_choice == "Q":
        print ("Goodbye!")
        return False
    if user_choice not in ("1", "2", "3", "4", "Q"):
        print ("Invalid input. Try Again.")
        return True

    first_number = float (input ("First Number: "))
    second_number = float (input ("Second Number: "))


    if user_choice == "1":
        Total = first_number + second_number
    elif user_choice == "2":
        Total = first_number - second_number
    elif user_choice == "3":
        Total = first_number * second_number
    elif user_choice == "4":
        if second_number == 0:
            print ("Error: Division by zero is not allowed...")
        else:
            Total = first_number / second_number
    else:
        print ("Goodbye")
    
    print (f"the answer is:  {Total}")
    
    run_again = input("Try Again? ").strip().upper()
    if run_again == "Y":
        calculator()

while calculator():
    pass