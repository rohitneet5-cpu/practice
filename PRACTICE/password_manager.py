correct_password = "python123"

for attempt in range(3):
    password = input("Enter a password: ")
    if password == correct_password:
        print("access granted")
        break
    else:
        print("access denied")