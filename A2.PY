try:
    num1=int(input("Enter number1: "))
    num2=int(input("Enter number2: "))
    result=num1/num2
    print("Result1:", result1)
    print("Result2:", result2)

except ValueError as e:
    print("Exception Occured")
except ZeroDivisionError as e:
    print("Division by zero is not possible")
except NameError as e:
    print("Variable not declared")
finally:
    print("End of execution ")
