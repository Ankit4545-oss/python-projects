#Marks calculator
subjects = []
marks = []
n = int(input("Enter the numver of subject : "))
for i in range(n):
    sub = input(f"Enter subject {i+1} name : ")
    score = float(input(f"Enter the marks for {sub} (out of 100): "))
    subjects.append(sub)
    marks.append(score)
total = sum(marks)
percentage = (total/(n*100)*100)
#Grade Calculation 
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage>=70:
    grade = "B"
elif percentage>=60:
    grade = "C"
elif percentage>=50:
    grade = "D"
else:
    grade = "F"

#Display Result
print("\n-----Result-----")
for i in range(n):
    print(f"{subjects[i]}: {marks[i]}")
print(f"Total Marks : {total}/{n*100}")
print(f"Percentage : {percentage:.2F}%")
print(f"grade : {grade}")
