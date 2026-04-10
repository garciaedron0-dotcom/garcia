student_name_ebg = input("Enter student name: ")

grade1_ebg = float(input("Enter grade for Subject 1: "))
grade2_ebg = float(input("Enter grade for Subject 2: "))
grade3_ebg = float(input("Enter grade for Subject 3: "))

average_grade_ebg = (grade1_ebg + grade2_ebg + grade3_ebg) / 3

if average_grade_ebg >= 90:
    remark_ebg = "Excellent"
elif average_grade_ebg >= 85:
    remark_ebg = "Very Good"
elif average_grade_ebg >= 80:
    remark_ebg = "Good"
elif average_grade_ebg >= 75:
    remark_ebg = "Fair"
else:
    remark_ebg = "Failed"

print("\n----- STUDENT GRADE ANALYZER -----")
print("Student Name:", student_name_ebg)
print("Average Grade:", round(average_grade_ebg, 2))
print("Remark:", remark_ebg)
