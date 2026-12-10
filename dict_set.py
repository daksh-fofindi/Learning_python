#here we gonna learn about sets and dictionary
"""
#taling input from user
stu1 , sco1 = input("Enter the student name and the score separated by space: ").split()
sco1 = int(sco1)
stu2 , sco2 = input("Enter the student name and the score separated by space: ").split()
sco2 = int(sco2)
stu3 , sco3 = input("Enter the student name and the score separated by space: ").split()
sco3 = int(sco3)
stu4 , sco4 = input("Enter the student name and the score separated by space: ").split()
sco4 = int(sco4)
stu5 , sco5 = input("Enter the student name and the score separated by space: ").split()
sco5 = int(sco5)

#making its dictionary
student = {
    "name1:" : stu1,
    "pyscore1:" : sco1,
    "name2:" : stu2,
    "pyscore2:" : sco2,
    "name3:" : stu3,
    "pyscore3:" : sco3,
    "name4:" : stu4,
    "pyscore4:" : sco4,
    "name5:" : stu5,
    "pyscore5:" : sco5
}
#printing values
print("Students details are: \n", student.items())
max_marks = max(sco1, sco2, sco3, sco4, sco5)
print("Highest marks is: ", max_marks)
min_marks = min(sco1, sco2, sco3, sco4, sco5)
print("Minimum marks is: ", min_marks)
avg_marks = (sco1 + sco2 + sco3 + sco4 + sco5)/5
print("The average marks of all the student is: ", avg_marks)
upstu , upsco = input("Enter student name and marks to add: ").split()
upsco = int(upsco)
student.update({"name6:":upstu,"pyscore6:":upsco})
print("The updated dict is :", student)
upscostu = int(input("Enter the score to update student1's marks: "))
student.update({"pyscore1:" : upscostu})
print("The updated dict is: ", student)
"""

#sets
set1 = set()
set2 = set()
mark11, mark12, mark13, mark14, mark15 = map(int, input("Enter the student1 details of total 5 sybject marks by space: ").split())
set1 = {mark11, mark12, mark13, mark14, mark15}
mark21, mark22, mark23, mark24, mark25 = map(int, input("Enter the student2 details of total 5 sybject marks by space: ").split())
set2 = {mark21, mark22, mark23, mark24, mark25}

#printing multiple methods
print("Union of both set is: ", set1.union(set2))
print("Intersection of both set is: ", set1.intersection(set2))
a = int(input("Enter the element to add to set1: "))
set1.add(a)
print(set1)
b = int(input("Enter the element to remove from set2 that has been already entered: "))
set2.discard(b)     #returns no error if element isn't present in the set, it removes the element
print(set2)
print("The updated set1 is: ", set1)
print("The updated set2 is: ", set2)
set1.clear()
set2.pop()
print("The updated set1 is: ", set1)
print("The updated set2 is: ", set2)
