def calculator():
    print("---Simple calculator---")
    print("1. addition ")
    print("2. subtraction")
    print("3. multiplication")
    print("4. divison")
    choice = int(input("Choose the number between (1-4) : "))
    num1 = float(input("Enter the first number : "))
    num2 = float(input("Enter the second number : "))
    if choice == 1:
        print( f" Addition of the numbers are : {num1+num2}")
    elif choice == 2:
        print(f"Subtraction of two numbers are : {num1-num2}")
    elif choice == 3:
        print(f"Multiplication of two numbers are : {num1*num2}")
    elif choice == 4:
        print(f"Division of two numbers are : {num1/num2}")
    else:
        print("Invalid choice  try between (1-4)")

calculator()