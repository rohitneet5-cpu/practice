try:
   num = int(input("Enter number: "))
   print(10 / num)

except ZeroDivisionError:
   print("Number 0 can not be")

except ValueError:
   print("Enter numbers only.")