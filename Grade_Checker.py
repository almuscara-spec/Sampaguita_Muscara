# AYASHA MARGAUX L. MUSCARA
# 8 -   SAMPAGUITA
# 9/17/26
# Grade checker

grade = int(input("Enter your grade: "))

valid_grade = 0 >= grade <= 100

if grade is valid_grade:
    print("Valid grade")
else:
    print("Invalid grade. Grade must be between 0 and 100")