# Student Welcome program
studentName=input("Enter student name:")
courseName=input("Enter course name:")
favourite_programming_language = input("Enter favourite programming language:")
age=int(input("Enter student age:"))
if age>=18:
    print("adult student")
else:
    print("age not enough")

studentScore=int(input("Enter your score"))
if studentScore>=80:
    print("Excellent")
elif studentScore>=70:
    print("Very Good")
elif studentScore>=50:
    print("pass")
else:
    print("Fail")
