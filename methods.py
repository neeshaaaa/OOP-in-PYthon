class Student:
    college_name= "Ncit" 

    def __init__(self, name, marks):
        self.name=name
        self.marks=marks
        print("adding new students in database")

    def welcome(self):                  #self is compulsory
        print("welcome student", self.name)

    def get_marks(self):
        return self.marks

s1= Student("Neesha", 98)
print(s1.name, s1.marks)
s1.welcome()
print(s1.get_marks())
 