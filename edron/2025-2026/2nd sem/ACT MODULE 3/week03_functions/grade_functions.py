def calculate_average_ebg(grades):
    return sum(grades) / len(grades)


def get_remark_ebg(averagegrade_ebg):
    if averagegrade_ebg >= 90:
        return "Excellent"
    elif averagegrade_ebg >= 85:
        return "Very Good"
    elif averagegrade_ebg >= 80:
        return "Good"
    elif averagegrade_ebg >= 75:
        return "Fair"
    else:
        return "Failed"


grade1_ebg = float(input("Enter grade for Subject 1: "))
grade2_ebg = float(input("Enter grade for Subject 2: "))
grade3_ebg = float(input("Enter grade for Subject 3: "))

average_grade_ebg = calculate_average_ebg([grade1_ebg, grade2_ebg, grade3_ebg])
remark_ebg = get_remark_ebg(average_grade_ebg)

print("\n----- GRADE PROCESSOR -----")
print("Average Grade:", round(average_grade_ebg, 2))
print("Remark:", remark_ebg)
