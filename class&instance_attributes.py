#Class.attr
#obj.attr

#obj attr > class attr    (higher preference )

class Student:
    college_name= "Ncit" 
    name= "Anonymous"

    def __init__(self, name, marks):
        self.name=name
        self.marks=marks
        print("adding new students in database")

s1= Student("Neesha", 98)
print(s1.name, s1.marks)
print(Student.name)
print(s1.college_name) 