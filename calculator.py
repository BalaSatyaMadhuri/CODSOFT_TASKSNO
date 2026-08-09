print("\n---CALCULATOR---")
def show_menu():
    print("\n1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Exit")

def addition():
    print("\nAddition: ", num1 + num2)
    
def subtraction():
    print("\nSubtraction: ", num1 - num2)
    
def multiplication():
    print("\nMultiplication: ", num1 * num2)

def division():
    global num2 
    
    while True: 
        
        try:
            result = num1 / num2
            print("\nDivision: ",result)
            break
            
        except ZeroDivisionError:
            print("\nCannot divide by zero")
            num2 = float(input("\nEnter Second Number: "))
        
    
while True:
    show_menu()
    choice = int(input("\nEnter your Choice (1-5): "))
    
    if choice == 5:
        print("Thank You!")
        break
        
    elif choice == 1 or choice == 2 or choice == 3 or choice == 4:
        num1 = float(input("\nEnter First Number: "))
        num2 = float(input("Enter Second Number: "))
    
        if choice == 1:
             addition()
    
        elif choice == 2:
             subtraction()
        
        elif choice == 3:
             multiplication()
        
        elif choice == 4:
             division()
              
    else:
        print("Invalid choice")