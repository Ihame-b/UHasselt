grade = int(input("Enter your grade: "))

if grade >= 90:
    grade_letter = "A"
elif grade >= 70:
    grade_letter = "B"
elif grade >= 50:
    grade_letter= "C"
else:
    grade_letter= "D"

if grade_letter == "A":
    print(f"Your grade of {grade} earns you an {grade_letter} in this course.")
else:
    print(f"Your grade of {grade} earns you a {grade_letter} in this course.")

