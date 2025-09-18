try:
    a=int(input("Enter the 1.number :"))
    b=int(input("Enter the 2.number :"))
    print(a/b)
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Invalid number format")
finally:
    print("Thanks for uisng the program!")
