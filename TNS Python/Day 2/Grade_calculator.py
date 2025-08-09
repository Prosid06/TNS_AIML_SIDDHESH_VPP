score = int(input("Enter exam score (0-100): "))
attendance = int(input("Enter attendance percentage (0-100): "))

if score >= 50:
    if attendance >= 75:
        print("Pass")
    else:
        print("Failed because of attendance")
else:
    if attendance >= 75:
        print("Fail because of score")
    else:
        print("Fail beacause of score and attendance")
