# Assign a letter value to the grades earned by a student in his/her course. 
# The letter value equivalent of the grades are as follows:

# A -> 90 and above
# B -> 70 and above
# C -> 50 and above
# D -> 0-50
# Take in the grades from the user using the input function and
# print out the following statement based on the above grading scheme

# “Your grade of Y earns you an X in this course”

# where X stands for one of the four letter grades,
# A to D, and Y is the grades received as input from the user,
# which you can assume will always be between 
#  to 
# .

# [Hint: use if statements.]

# Example
# Input:

# 91
# Output:

# Your grade of 91 earns you an A in this course.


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

