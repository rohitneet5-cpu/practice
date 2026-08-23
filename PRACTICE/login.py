try:
   password = input("Enter Password: ")
   correct_password = "rohi@737"

   if password == correct_password:
      print("Login Successful")

   else:
      raise ValueError("Wrong Password")

except ValueError as e:
    print(e)