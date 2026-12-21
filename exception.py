class student:
    def __init__(self,s_name,marks):
        self.name=s_name
        self.marks=marks
        try:
         if marks <= 0:
            raise ValueError("invalid marks")
         print(marks)
        except ValueError as v:
           print(v)
    def display(self):
       print("name of student:",self.name)
       print("marks of the student",self.marks)
s=student("rahul",0)
s.display()
           