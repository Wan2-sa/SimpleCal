#Simple Python Calculator

#Declaration of Operator Choice
Operator = input("Enter an Operator (+ - * / % **):" )

#Declaration of the numbers to perform the operation on
Num1 = float(input("Enter First Number: "))
Num2 = float(input("Enter Second Number: "))

#Defining Functions
def add(Num1,Num2):
   return Num1 + Num2

def subtract(Num1,Num2):
    return Num1 - Num2

def multiply(Num1,Num2):
    return Num1 * Num2

def devide(Num1,Num2):
    return Num1/Num2

def power(Num1,Num2):
    return Num1 ** Num2

def modulus(Num1,Num2):
    return Num1 % Num2 

#Checking the Operator Chosen

if Operator == "+":
    results = add(Num1,Num2)
    print(round(results,3))

elif Operator == "-":
    results = subtract(Num1,Num2)
    print(round(results,3))

elif Operator == "*":
    results = multiply(Num1,Num2)
    print(round(results,3))

elif Operator == "/":
    if Num2 != 0:
        results = devide(Num1,Num2)
        print(round(results,3))
    else:
        print("Error: Cannot divide by zero.")
    

elif Operator == "**":
    results = power(Num1,Num2)
    print(round(results,3))

elif Operator == "%":
    results = modulus(Num1,Num2)
    print(round(results,3))

else: 
    print(f"{Operator} Please Enter a valid operator")
     