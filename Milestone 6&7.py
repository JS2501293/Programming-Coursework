#milestone 6
def grades_sort(students):
   result = student.copy()
    n = len(result)
    for i in range(n - 1):
      for j in range(n - 1 - i):
          if
            result[j].calculate_average() >
            result[j+1].calculate_average():
    result[j], result[j+1] = result[j+1], result[j]
return result 


#milestone 7
def save_students(students, filename):
    with open(students, "w") as file
       extra = getattr(students, "major") or getattr(students, "program_title")
       grades = 

if not line:
      continue
         kind, name, student_id, extra, grades = line.split("|")
           student_id = int(student_id) 
          if kind == "Undergraduate":
                s = UndergraduateStudent(name, student_id, extra)
          elif kind == "Graduate":
                s = GraduateStudent(name, student_id, extra)
          else 
                  s = Student(name, student_id)
        for g in grades.split(","):
                    if g:
                        value = float(g)
                        s.add_grades(int(value) if value.is_integer() else value)
                students.append(s)
    except FileNotFoundError:
        print(f"File '{filename}' was not found.")
    return students

if __name__ == "__main__":
    undergrad1 = UndergraduateStudent("Joury Rany", 2008, "Electrical")
    undergrad1.add_grades(90)
    undergrad1.add_grades(80)
    undergrad1.add_grades(70)

    undergrad2 = UndergraduateStudent("jana mohamed", 2015, "Mechanical")
    undergrad2.add_grades(85)
    undergrad2.add_grades(75)
    undergrad2.add_grades(95)

    grad = GraduateStudent("Jermeen Rany", 3000, "software")
    grad.add_grades(56)
    grad.add_grades(45)
    grad.add_grades(23)
    
 students = [undergrad1, undergrad2, grad]
  
  print("Sorted by average (ascending):")
    for s in Grades_sort(students):
        print(f"{s.name}: {s.calculate_average():.2f}")
 save_students(students, "students.txt")
 
  print()
    print("Read from file:")
    for s in read_students("students.txt"):
        s.display_info()
        print()

    print("Reading a file that does not exist:")
    read_students("missing.txt")
 
