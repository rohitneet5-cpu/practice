text = input("write todays's note: ")

with open ("diary.txt", "a") as file:
    file.write(text + "\n")

print("Diary Saved Successfully!")
