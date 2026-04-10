grades_ebg = []

for i_ebg in range(5):
    grade = float(input(f"Enter grade {i_ebg + 1}: "))
    grades_ebg.append(grade)

average_grade_ebg = sum(grades_ebg) / len(grades_ebg)
highest_grade_ebg = max(grades_ebg)
lowest_grade_ebg = min(grades_ebg)

print("\nAverage Grade:", round(average_grade_ebg, 2))
print("Highest Grade:", highest_grade_ebg)
print("Lowest Grade:", lowest_grade_ebg)
