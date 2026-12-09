import unittest
import os

def read_students(filename):
    students = []
    try:
        with open(filename, "r") as f:
            for line in f:
                line = line.strip()
                if line == "":
                    continue
                kind, name, sid, extra, grades = line.split("|")
                if kind == "G":
                    s = GraduateStudent(name, sid, extra)
                elif kind == "U":
                    s = UndergraduateStudent(name, sid, extra)
                else:
                    s = Student(name, sid)
                for g in grades.split(","):
                    if g != "":
                        s.add_grades(float(g))
                students.append(s)
    except FileNotFoundError:
        return []
    return student 
    
class TestStudentSystem(unittest.TestCase):
    def test_valid_grades_average(self):
        s = Student("Ali", "1")
        for g in (80, 90, 100):  
            s.add_grades(g)
        self.assertEqual(s.calculate_average(), 90) 

    def test_invalid_grades_rejected(self):
        s = Student("Ali", "1")
        for bad in (-1, 101, "abc", None):
            with self.assertRaises(ValueError):
                s.add_grades(bad)
        self.assertEqual(s.get_grades(), [])

    def test_boundary_grades_accepted(self):
        s = Student("Ali", "1")
        s.add_grades(0)
        s.add_grades(100)
        self.assertEqual(s.get_grades(), [0, 100])

    def test_no_grades(self):
        s = Student("Ali", "1")
        self.assertEqual(s.calculate_average(), 0)
        self.assertEqual(s.calculate_grade(), "N/A")

    def test_file_read_correctly(self):
        u = UndergraduateStudent("Sara", "2", "CS")
        g = GraduateStudent("Omar", "3", "MSc AI")
        for x in (70, 80, 90):
            u.add_grades(x)
            g.add_grades(x + 5)
        save_students([u, g], "test_students.txt")
        loaded = read_students("test_students.txt")
        os.remove("test_students.txt")
        self.assertEqual(len(loaded), 2)
        self.assertEqual(loaded[0].name, "Sara")
        self.assertEqual(loaded[0].major, "CS")
        self.assertEqual(loaded[1].program_title, "MSc AI")
        self.assertEqual(loaded[0].calculate_average(), 80)
        self.assertEqual(loaded[1].calculate_average(), 85)

    def test_missing_file(self):
        self.assertEqual(read_students("no_such_file.txt"), [])

    def test_sorting(self):
        a, b, c = Student("A", "1"), Student("B", "2"), Student("C", "3")
        a.add_grades(90)
        b.add_grades(50)
        c.add_grades(70)
        names = [s.name for s in grades_sort([a, b, c])]
        self.assertEqual(names, ["B", "C", "A"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
