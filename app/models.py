class Person:
    def __init__(self,id,name,department):
         if id <= 0:
            raise ValueError("Student ID must be positive")
         if not name.strip():
            raise ValueError("Student name cannot be empty")
         if not department.strip():
            raise ValueError("Department cannot be empty")
         self.id=id
         self.name=name
         self.department=department
    def Display_Details(self):
        print("student id:",self.id)
        print("student name: ",self.name)
        print("student department:",self.department)       
class Student(Person):
    def __init__(self,id,name,department,marks):
         if len(marks) != 4:
            raise ValueError("Student must have exactly 4 subject marks")
         for mark in marks:
            if mark < 0 or mark > 100:
                raise ValueError("Marks must be between 0 and 100")
         super().__init__(id,name,department)
         self.__marks=marks
    def get_marks(self):
        return self.__marks
    def set_marks(self,new_marks):
        if len(new_marks)!=4:
            raise ValueError("student have exactly 4 subjects ")

        for mark in new_marks:
            if mark<0 or mark>100:
                raise ValueError("marks must be between 0 and 100")
        
        self.__marks=new_marks
    def __len__(self):
        return len(self.__marks)
    def __str__(self):
        return f"student id:{self.id} \n Name:{self.name}\n Student Department:{self.department}"
    def Display_Details(self):
        super().Display_Details()
        print("marks:",self.__marks)
        print("total:",self.Calculate_Total())
        print("percentage:",self.Calculate_Percentage())
        print("grade:",self.Calculate_Grade())
    def Calculate_Total(self):
        total=sum(self.__marks)
        return total
    def Calculate_Percentage(self):
        total=self.Calculate_Total()
        percentage=(total/(len(self.__marks)*100))*(100)
        return percentage
    def Calculate_Grade(self):
        percentage=self.Calculate_Percentage()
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
        
try:
    s1=Student(101,"josh","Cse",[56,78,96,78])
    s1.Display_Details()
except ValueError as e:
    print("Error:", e)
finally:
    print("student validation complete")
print("old marks:",s1.get_marks())
s1.set_marks([45,67,98,67])
print("new marks:",s1.get_marks())
s1.Display_Details()