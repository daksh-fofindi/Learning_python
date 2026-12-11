#in this code we gonna learn while, for loop and range using result example
stu_cnt = int(input("Enter the student count : "))
sub_cnt = int(input("Enter the subject count : "))
stu_list = []
mrk1_list = []
mrk2_list = []
mrk3_list = []

for i in range(stu_cnt) :
    val = input(f"Enter student {i+1} name: ")
    stu_list.append(val)


#taking marks
for j in range(sub_cnt) :
    marks = list(map(int, input(f"Enter subject {j+1} marks for student {i-1} : ").split()))
    mrk1_list.append(marks)


#student 2
for k in range(sub_cnt) :
    marks = list(map(int, input(f"Enter subject {k+1} marks for student {i} : ").split()))
    mrk2_list.append(marks)


for l in range(sub_cnt) :
    marks = list(map(int, input(f"Enter subject {l+1} marks for student {i+1} : ").split()))
    mrk3_list.append(marks)



#calculations
total1 = 0    #defining variables
total2 = 0
total3 = 0

#marks 1
for mrk1 in mrk1_list :
    total1 += sum(mrk1)
    
#mark2
for mrk2 in mrk2_list :
    total2 += sum(mrk2)
    
#mark3
for mrk3 in mrk3_list :
    total3 += sum(mrk3)
    
per1 = (total1/300)*100
per2 = (total2/300)*100
per3 = (total3/300)*100

grade1 = ""
grade2 = ""
grade3 = ""


#assigning grades
if(90<=per2<=100):
    grade2 = "A+"
elif(80<=per2<=89):
    grade2 = "A"
elif(70<=per2<=79):
    grade2 = "B"
elif(60<=per2<=69):
    grade2 = "C"
elif(40<=per2<=59):
    grade2 = "D"
else:
    grade2 = "FAIL"
    
if(90<=per1<=100):
    grade1 = "A+"
elif(80<=per1<=89):
    grade1 = "A"
elif(70<=per1<=79):
    grade1 = "B"
elif(60<=per1<=69):
    grade1 = "C"
elif(40<=per1<=59):
    grade1 = "D"
else:
    grade1 = "FAIL"
    
if(90<=per3<=100):
    grade3 = "A+"
elif(80<=per3<=89):
    grade3 = "A"
elif(70<=per3<=79):
    grade3 = "B"
elif(60<=per3<=69):
    grade3 = "C"
elif(40<=per3<=59):
    grade3 = "D"
else:
    grade3 = "FAIL"
    
#printing the results
print("=========The 3 students result is as below==========")
print("The student name: ",stu_list[0],"\n","Score out of 300: ", total1,"\n","Percentage(%): ", per1, "\n","Grade: ", grade1,"\n","Subject1 marks: ",mrk1_list[0],"\n","Subject2 marks: ",mrk1_list[1],"\n","Subject3 marks: ",mrk1_list[2],)
print("----------------------------------------------")
print("The student name: ",stu_list[1],"\n","Score out of 300: ", total2,"\n","Percentage(%): ", per2, "\n","Grade: ", grade2,"\n","Subject1 marks: ",mrk2_list[0],"\n","Subject2 marks: ",mrk2_list[1],"\n","Subject3 marks: ",mrk2_list[2],)
print("----------------------------------------------")
print("The student name: ",stu_list[2],"\n","Score out of 300: ", total3,"\n","Percentage(%): ", per3, "\n","Grade: ", grade3,"\n","Subject1 marks: ",mrk3_list[0],"\n","Subject2 marks: ",mrk3_list[1],"\n","Subject3 marks: ",mrk3_list[2],)
print("----------------------------------------------")