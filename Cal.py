import os
def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    return a/b
opperations_dict={
    "+":add,
    "-":subtract,
    "*":multiply,
    "/":divide
}
def calculator():
    number1=float(input("Enter the Frist number :"))
    for symbol in opperations_dict:
        print(symbol)
    continue_flage=True
    while continue_flage:
        op_symbol=input("Pick an opperation :")
        number2=float (input("Enter the next number :"))
        calulator_function=opperations_dict[op_symbol]
        output=calulator_function(number1,number2)
        print(f"{number1}{op_symbol}{number2}={output}") 

        should_continue=input(f"Enter 'y' to continue calculation with {output} or 'n' to start a new calculation or 'x' to exit").lower()
        if should_continue=='y':
            number1=output
        elif should_continue=='n':
            continue_flage=False
            os.system('cls')
            calculator()
        elif should_continue=='x':
            continue_flage=False
            print("Bye")
calculator()