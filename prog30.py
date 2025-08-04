try:
    num1 = int(input("Enter the first number for dividing: "))
    num2 = int(input("Enter the second number for dividing: "))
    result = num1 / num2
    print("Result: ",result)

except ZeroDivisionError:
    print("ERROR: A number cannot be divided by 0")

except ValueError:
    print("ERROR: Please enter numbers only")