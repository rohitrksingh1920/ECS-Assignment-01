# Student Result Management System, calculate total, average and grade

student_name = input("Enter student name: ")
roll_number = input("Enter roll number: ")

marks = []
for i in range(5):
    subject_marks = float(input(f"Enter marks for subject {i+1}: "))
    marks.append(subject_marks)

total = sum(marks)
average = total / len(marks)

# Grade determination
if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
else:
    grade = "Fail"

print("\n--- Student Result Report ---")
print("Name:", student_name)
print("Roll Number:", roll_number)
print("Total Marks:", total)
print("Average Marks:", average)
print("Grade:", grade)
