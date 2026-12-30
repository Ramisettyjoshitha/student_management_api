class Student:
    def __init__(self,id,name,department,marks):
         if id <= 0:
            raise ValueError("Student ID must be positive")
         if not name.strip():
            raise ValueError("Student name cannot be empty")
         if not department.strip():
            raise ValueError("Department cannot be empty")
         if len(marks) != 4:
            raise ValueError("Student must have exactly 4 subject marks")
         for mark in marks:
            if mark < 0 or mark > 100:
                raise ValueError("Marks must be between 0 and 100")
         self.id=id
         self.name=name
         self.department=department
         self.marks=marks
    def __len__(self):
        return len(self.marks)
    def __str__(self):
        return f"student id:{self.id} \n Name:{self.name}\n Student Department:{self.department}"
    def display_details(self):
        print("student id:",self.id)
        print("student name: ",self.name)
        print("student department:",self.department)
        print("marks:",self.marks)
        print("total:",self.Calculate_total())
        print("percentage:",self.Calculate_percentage())
        print("grade:",self.Calculate_grade())
    def Calculate_total(self):
        total=sum(self.marks)
        return total
    def Calculate_percentage(self):
        total=self.Calculate_total()
        percentage=(total/(len(self.marks)*100))*(100)
        return percentage
    def Calculate_grade(self):
        percentage=self.Calculate_percentage()
        if percentage >= 90:
            return "Grade: A+"
        elif percentage >= 80:
            return "Grade: A"
        elif percentage >= 70:
            return "Grade: B"
        elif percentage >= 60:
            return "Grade: C"
        elif percentage >= 50:
            return "Grade: D"
        else:
            return "Grade: F"

s1=Student(101,"josh","Cse",[56,78,96,78])
try:
    s1.display_details()
except ValueError as e:
    print("Error:", e)
finally:
    print("student validation complete")

