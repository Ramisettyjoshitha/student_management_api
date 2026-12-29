class Student:
    def __init__(self,id,name,department,marks):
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

s1=Student(101,"joshitha","Cse",[56,78,96,78])
s2=Student(102,"junnu","Aiml",[34,67,89,60])
print(s1)