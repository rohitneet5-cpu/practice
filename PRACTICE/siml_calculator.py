# simple calculator


a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("sum: ", a + b)
print("difference: ", a - b)
print("product: ", a * b)
if b != 0:
    print("quotient: ", a / b)
else:
    print("cannot divide by zero")
    
    