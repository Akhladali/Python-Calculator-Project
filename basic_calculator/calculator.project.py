def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

def modulus(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a % b

def floor_div(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a // b

def power(a, b):
    return a ** b

def save_history(history_text):
    prev.append(history_text)
    with open("history.txt","a") as history:
        history.write(history_text + "\n")  

def calculate_and_store(a, b, operator, result):
    print("Result:", result)
    history_text = f"{a} {operator} {b} = {result}"
    save_history(history_text)


prev = []
try:
    with open("history.txt","r") as history:
        for i in history:
            prev.append(i.strip())
except FileNotFoundError:
    pass

ask = ""
while ask != "no":
    print("Calculator:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus Divison i.e (REMAINDER)")
    print("6. Floor Division i.e(DIVISON WITHOUT DECIMAL)")
    print("7. Power")
    print("8. History")
    print("9. Clear History")

    try:
        choice = int(input("Enter your choice (1-9): "))
    except ValueError:
        print("ERROR !! Enter the valid numbers i.e only integers")
        continue
    if choice >= 1 and choice <= 7:
    
        try:
            a = float(input("Enter 1st number: "))
        except ValueError:
            print("ERROR!! Enter only real numbers")
            continue
        try:
            b = float(input("Enter 2nd number: "))
        except ValueError:
            print("ERROR!! Enter only real numbers")
            continue

        if choice == 1:
            result = round(add(a, b),2)
            print("Result: ",result)
            print("------------------------------------------")
            history_text = f"{a} + {b} = {result}"
            save_history(history_text)   

        elif choice == 2:
            result = round(sub(a, b),2)
            print("Result: ",result)
            print("------------------------------------------")
            history_text = f"{a} - {b} = {result}"
            save_history(history_text)   


        elif choice == 3:
            result = round(mul(a, b),2)
            print("Result: ",result)
            print("------------------------------------------")
            history_text = f"{a} x {b} = {result}"
            save_history(history_text)   

        elif choice == 4:
            result = div(a, b)
            if isinstance(result, (int,float)):
                result = round((result),2)
            print(f"Result: ",result)
            print("------------------------------------------")
            history_text = f"{a} / {b} = {result}"
            save_history(history_text)   

        elif choice == 5:
            result = modulus(a, b)
            if isinstance(result, (int,float)):
                result = round((result),2)
            print(f"Result: ",result)
            print("------------------------------------------")
            history_text = f"{a} % {b} = {result}"
            save_history(history_text)   
 

        elif choice == 6:
            result = floor_div(a, b)
            if isinstance(result, (int,float)):
                result = round((result),2)
            print(f"Result: ",result)
            print("------------------------------------------")
            history_text = f"{a} // {b} = {result}"
            save_history(history_text)   

        elif choice == 7:
            result = power(a, b)
            print(f"Result: ",result)
            print("------------------------------------------")
            history_text = f"{a} ^ {b} = {result}"
            save_history(history_text)   
                
    elif choice == 8:
        print("Calculation History:")
        if not prev:
            print("No History Available")
        else:
            for i in prev:
                print(i)   

    elif choice == 9:
        prev.clear()
        with open("history.txt","w") as history:
            pass
        print("History Cleared Successfully!!")
            
    else:
        print("Invalid choice !! You are out of the range ")
    ask = ""
    while ask != "yes" and ask != "no":
        ask = input("Do you want to continue? :").lower()
        if ask != "yes" and ask != "no":
            print("Please enter a valid choice")

print("Thank You for using")
