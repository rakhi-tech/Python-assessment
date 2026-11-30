class student:
    college_name="Imcc"
    @classmethod
    def change_collegename(cls):
        cls.college_name="shivaji"

    @staticmethod
    def checkpass(mark):
        if mark >=40:
            return "Pass"
        else:
            return "fail"
    

    def __init__(self,s_id,s_name,course):
        self.s_id=s_id
        self.s_name=s_name
        self.course=course
    @staticmethod
    def calculate_marks(*marks):
        total = 0
        for n in marks:
            total = total + n
        return total
    @staticmethod
    def display_student(**details):
        for key,value in details.items():
            print(key,":",value)
    def even_number():
        for i in range(1,11,2):
            yield i
    for x in even_number():
        print(x)
            
    def display(self):
        print("id:",self.s_id)
        print("name:",self.s_name)
        print("course:",self.course)
        print("college:",student.college_name)
c=student(101,"rakhi","python")
c.display()
print(student.checkpass(45))
student.change_collegename()
print(student.college_name)
print(student.calculate_marks(0,80,65,90))
print(student.display_student(name="rakhi",age="22", course="mca"))
print(student.display_student(name="rahul",age="24", course="b.com"))



    
        