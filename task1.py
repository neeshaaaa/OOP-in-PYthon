#Create a student class that takes name & marks of 3 subjects as arguments in constructor. Then create a method to print the average.

class Student:
    def __init__(self, name,marks):
        self.name=name
        self.marks=marks

    def get_average(self):
        sum=0
        for val in self.marks:
            sum += val
        print("Hello", self.name, " your average score is: ", sum/3)

s1= Student("Neesha", [80,81 ,90])
s1.get_average()

s1.name="Nilam"
s1.get_average()


