class Student_ebg:
    def __init__(self, name, student_id, course):
        self.name = name
        self.student_id = student_id
        self.course = course
    
    def display_student_ebg(self):
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Course:", self.course)

student1_ebg = Student_ebg("Maria", "2023-001", "BSIS")
student1_ebg.display_student_ebg()
