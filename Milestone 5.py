if __name__ == "__main__":
    undergrad = UndergraduateStudent("Joury Rany", 2082, "Electrical")
    undergrad.add_grades(90)
    undergrad.add_grades(84)
    undergrad.add_grades(72)

    grad = GraduateStudent("Jermeen Rany", 3031, "software")
    grad.add_grades(60)
    grad.add_grades(55)
    grad.add_grades(34)
    
    undergrad.display_info()
    print() 
