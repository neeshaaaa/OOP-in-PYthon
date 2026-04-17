class Student:
    def __init__(self, name,marks):
        self.name=name
        self.marks=marks
    @staticmethod   #decorator(converts normal function to static  method )
    def hello():
        print("hello.")

s1= Student("Neesha", 90)
s1.hello()