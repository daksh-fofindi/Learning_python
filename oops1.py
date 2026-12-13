#here problem is: create student class that takes name and marks of 
#3 subjects as arguments in constructor.
# then create a method to print the average

class Student:
    def __init__(self, name, mark1, mark2, mark3):
        self.name = name
        self.mark1 = mark1
        self.mark2 = mark2
        self.mark3 = mark3
        
    def avg_mrk(self):
        avg = (self.mark1 + self.mark2 + self.mark3)/3
        return avg

stu_name = input("Enter the name of student: ")
stu_mrk1 = int(input("Enter mark 1: "))
stu_mrk2 = int(input("Enter mark 2: "))
stu_mrk3 = int(input("Enter mark 3: "))

s1 = Student(stu_name, stu_mrk1, stu_mrk2, stu_mrk3)
s1.avg_mrk()
print("The student name is: ", s1.name)
print("The average marks is: ", s1.avg_mrk())
