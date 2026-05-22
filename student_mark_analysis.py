import numpy as np
import matplotlib.pyplot as plt

students = [
    "Aarav", "Priya", "Rohan", "Sneha", "Aditya",
    "Kunal", "Neha", "Isha", "Rahul", "Ananya",
    "Vikram", "Pooja", "Amit", "Sakshi", "Yash",
    "Divya", "Aryan", "Meera", "Siddharth", "Kriti",
    "Manav", "Simran", "Harsh", "Tanvi", "Nikhil",
    "Ayesha", "Dev", "Riya", "Kabir", "Palak",
    "Varun", "Naina", "Dhruv", "Kiara", "Arjun",
    "Lavanya", "Parth", "Muskan", "Reyansh", "Tanya",
    "Om", "Ishita", "Krishna", "Mihir", "Sanika",
    "Ved", "Avni", "Ritesh", "Trisha", "Atharva"
]

np.random.seed(1)

#creating marks matrix with 30 rows(students) and 6 col(subjects)
marks = np.random.randint(35,100, size=(50,5))

#adding subject names
subjects = ["Math", "Science", "English", "Computer", "Physics"]

#Average marks of each student
student_avg = np.mean(marks, axis=1)

#Average marks of each subject
subject_avg = np.mean(marks, axis=0)

#finding toppers
topper_index = np.argmax(student_avg)

#lowest marks index 
lowest_index = np.argmin(student_avg)

#grading system
grades = []

for avg in student_avg:
    if avg >= 85:
        grades.append("A")
    elif avg >= 70:
        grades.append("B")

    elif avg >= 50:
        grades.append("C")

    else:
        grades.append("D")

#Ranking system

ranks = np.argsort(student_avg)[::-1]

#failed student
failed = np.where(np.any(marks < 40, axis=1))[0]

#subject toppers
sub_topper = np.argmax(marks, axis=0)

#Percent of students passes
pass_percentage = (
    (len(students) - len(failed)) / len(students) * 100

)

#subject average
print("\n" + "-" * 60)
print("SUBJECT AVERAGES")
print("-" * 60)

for sub, avg in zip(subjects, subject_avg):
    print(f"{sub:<12} : {avg:2f}")

#topper details
print("\n" + "-" * 60)
print("TOPPER DETAILS")
print("-" * 60)

print(f"Student Name : {students[topper_index]}")
print(f"Average      : {student_avg[topper_index]:.2f}")
print(f"Grade        : {grades[topper_index]}")

#lowest score
print("\n" + "-" * 60)
print("Lowest Score")
print("-" * 60)

print(f"Student Name : {students[lowest_index]}")
print(f"Average      : {student_avg[lowest_index]:.2f}")
print(f"Grade        : {grades[lowest_index]}")

#top 5 students
print("\n" + "-" * 60)
print("TOP 5 STUDENTS")
print("-" * 60)

for i in range(5):

    idx = ranks[i]

    print(
        f"{i+1}. "
        f"{students[idx]:<12}"
        f"Average: {student_avg[idx]:.2f}"
        f"   Grade: {grades[idx]}"
    )

#no of failed students
print("\n" + "-" * 60)
print("FAILED STUDENTS")
print("-" * 60)

if len(failed) == 0:

    print("No failed students")

else:

    for i in failed:
        print(students[i])

#subject topper
print("\n" + "-" * 60)
print("SUBJECT TOPPERS")
print("-" * 60)

for i in range(len(subjects)):

    topper = sub_topper[i]

    print(
        f"{subjects[i]:<12}"
        f"-> {students[topper]}"
        f" ({marks[topper][i]} marks)"
    )

#class statistucs
print("\n" + "-" * 60)
print("CLASS STATISTICS")
print("-" * 60)

print(f"Highest Average : {np.max(student_avg):.2f}")
print(f"Lowest Average  : {np.min(student_avg):.2f}")
print(f"Class Average   : {np.mean(student_avg):.2f}")
print(f"Pass Percentage : {pass_percentage:.2f}%")

#grade distribution
print("\n" + "-" * 60)
print("GRADE DISTRIBUTION")
print("-" * 60)

unique_grades, counts = np.unique(grades, return_counts=True)

for grade, count in zip(unique_grades, counts):

    print(f"Grade {grade} : {count} students")


#student report card
print("\n" + "=" * 60)
print(f"{'STUDENT REPORT CARD':^60}")
print("=" * 60)

student_name = input("\nEnter student name: ").title()

if student_name in students:

    student_id = students.index(student_name)

    print("\n" + "-" * 40)

    print(f"Student Name : {students[student_id]}")

    print("-" * 40)

    for i in range(len(subjects)):

        print(
            f"{subjects[i]:<12}"
            f": {marks[student_id][i]}"
        )

    print("-" * 40)

    print(f"Average      : {student_avg[student_id]:.2f}")

    print(f"Grade        : {grades[student_id]}")

    rank = np.where(ranks == student_id)[0][0] + 1

    print(f"Rank         : {rank}")

else:

    print("\nStudent not found!")


# display section

with open("student_data.txt", "w") as f:
    f.write("\n" + "=" * 60 + "\n")
    f.write("     STUDENT PERFORMANCE MANAGEMENT SYSTEM\n")
    f.write("=" * 60 + "\n\n")

    f.write(f"\nTotal Students : {len(students)}\n")
    f.write(f"Total Subjects : {len(subjects)}\n\n")

#student table
    f.write("\n" + "-" * 60 + "\n")
    f.write("COMPLETE STUDENT RECORD\n")
    f.write("-" * 60 + "\n")

    header = (
        f"{'Name':<12}"
        f"{'Math':<8}"
        f"{'Science':<10}"
        f"{'English':<10}"
        f"{'Computer':<10}"
        f"{'Physics':<10}"
        f"{'Average':<10}"
        f"{'Grade':<8}\n"
    )

    f.write(header)

    f.write("-" * 60 + "\n")

    for i in range(len(students)):
        row = (
            f"{students[i]:<12}"
            f"{marks[i][0]:<8}"
            f"{marks[i][1]:<10}"
            f"{marks[i][2]:<10}"
            f"{marks[i][3]:<10}"
            f"{marks[i][4]:<10}"
            f"{student_avg[i]:<10.2f}"
            f"{grades[i]:<8}\n"
        )

        f.write(row)


print("\nStudent report saved successfully!")



















