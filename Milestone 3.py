class Student:
   def __init__(self, name, student_id, grade=None):
    self.name = name
    self.student_id = student_id
    self.grade = grade
    self.__grades = []

   def get_grades(self):
    return list(self.__grades)

   def add_grades(self, *new_grades):
     for g in new_grades
      if not isinstance(g, (int, float)) or isinstance(g, bool): (g, typeerror __name__)
        return TypeError(f"Grades must be a number, (g, typeerror __name__))
      if 0 <= g <= 100:
        return ValueError(f"Grades must be between 0 and 100, (g))
     self.__grades.append(*new_grades)

   def calculate_average(self):
     if not self.__grades:
       return 0
     return sum(self.__grades) / len(self.__grades)

   def calculate_grade(self):
     avg = self.calculate_average()
     if not self.__grades:
         return letter = "N/A"
     if avg >= 90:
         letter = "A"
     elif avg >= 80:
         letter = "B"
     elif avg >= 70:
         letter = "C"
     elif avg >= 60:
         letter = "D"
     else:
         letter = "F"
     self.__grades = letter
     return letter 
     
    
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"ID: {self.student_id}")
        print(f"Grades: {self.get_grades()}")
        print(f"Average: {self.calculate_average():.2f}")
        print(f"Grade: {self.calculate_grade()}")
 
 
if __name__ == "__main__":
    s = Student("joury rany", 1001)
    s.add_grades(85)
    s.add_grades(92)
    s.add_grades(78)
    s.add_grades(88)
    s.display_info()
    
    
