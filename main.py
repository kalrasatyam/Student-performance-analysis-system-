    # Student Performance Analysis System
# Course: Computational Thinking and Programming (2026CSAE100)

import csv
import os

FILE_NAME = "students.csv"
subjects = ["Maths", "Physics", "Chemistry", "English", "Programming"]
students = {}   # roll number -> [name, [marks of all subjects]]


def get_marks(subject):
    """Keep asking until marks are a number between 0 and 100."""
    while True:
        text = input("  Marks in " + subject + " (0-100): ")
        try:
            marks = float(text)
        except ValueError:
            print("  Please enter a number.")
            continue
        if marks < 0 or marks > 100:
            print("  Marks must be between 0 and 100.")
        else:
            return marks


def add_student():
    roll = input("Enter roll number: ").strip().upper()
    if roll == "":
        print("  Roll number cannot be empty.")
        return
    if roll in students:
        print("  This roll number already exists.")
        return
    name = input("Enter name: ").strip().title()
    if name == "":
        print("  Name cannot be empty.")
        return
    marks = []
    for subject in subjects:
        marks.append(get_marks(subject))
    students[roll] = [name, marks]
    print("  Student added.")


def student_average(roll):
    marks = students[roll][1]
    return sum(marks) / len(marks)


def subject_average(index):
    total = 0
    for roll in students:
        total = total + students[roll][1][index]
    return total / len(students)


def get_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"


def show_all():
    print("\nRoll No   Name                 Average  Grade")
    print("-" * 46)
    for roll in students:
        avg = student_average(roll)
        print(f"{roll:<10}{students[roll][0]:<21}{avg:<9.2f}{get_grade(avg)}")


def show_subject_averages():
    print("\nSubject-wise class average:")
    for i in range(len(subjects)):
        print(f"  {subjects[i]:<14}{subject_average(i):.2f}")


def top_and_bottom():
    best = lowest = None
    for roll in students:
        avg = student_average(roll)
        if best is None or avg > student_average(best):
            best = roll
        if lowest is None or avg < student_average(lowest):
            lowest = roll
    print(f"\n  Highest : {students[best][0]} ({student_average(best):.2f})")
    print(f"  Lowest  : {students[lowest][0]} ({student_average(lowest):.2f})")


def weak_subjects():
    print("\nWeak subjects (class average below 60):")
    found = False
    for i in range(len(subjects)):
        avg = subject_average(i)
        if avg < 60:
            print(f"  {subjects[i]} - average {avg:.2f}")
            found = True
    if not found:
        print("  None. All subjects are above 60.")


def student_summary():
    roll = input("Enter roll number: ").strip().upper()
    if roll not in students:
        print("  Roll number not found.")
        return
    name, marks = students[roll]
    print(f"\nSummary of {name} ({roll})")
    for i in range(len(subjects)):
        if marks[i] >= 40:
            result = "Pass"
        else:
            result = "Fail"
        print(f"  {subjects[i]:<14}{marks[i]:<8}{result}")
    avg = student_average(roll)
    print(f"  Average : {avg:.2f}")
    print(f"  Grade   : {get_grade(avg)}")


def class_summary():
    total = 0
    passed = 0
    for roll in students:
        avg = student_average(roll)
        total = total + avg
        if avg >= 40:
            passed = passed + 1
    print("\nCLASS SUMMARY")
    print(f"  Students        : {len(students)}")
    print(f"  Class average   : {total / len(students):.2f}")
    print(f"  Passed students : {passed}")
    top_and_bottom()
    weak_subjects()


def save_file():
    with open(FILE_NAME, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["roll_no", "name"] + subjects)
        for roll in students:
            writer.writerow([roll, students[roll][0]] + students[roll][1])
    print("  Data saved to", FILE_NAME)


def load_file():
    if not os.path.exists(FILE_NAME):
        print("  No saved file found.")
        return
    students.clear()
    with open(FILE_NAME) as f:
        reader = csv.reader(f)
        next(reader)                       # skip the heading row
        for row in reader:
            marks = [float(m) for m in row[2:]]
            students[row[0]] = [row[1], marks]
    print("  Loaded", len(students), "students from", FILE_NAME)


def main():
    load_file()
    while True:
        print("\n===== STUDENT PERFORMANCE ANALYSIS SYSTEM =====")
        print("1. Add student        5. Weak subjects")
        print("2. View all students  6. Student summary")
        print("3. Subject averages   7. Class summary")
        print("4. Top and lowest     8. Save data")
        print("0. Exit")
        choice = input("Enter your choice: ")

        if choice == "0":
            print("Thank you!")
            break
        elif choice not in ["1", "2", "3", "4", "5", "6", "7", "8"]:
            print("  Invalid choice.")
        elif choice == "1":
            add_student()
        elif len(students) == 0:
            print("  No students yet. Add a student first.")
        elif choice == "2":
            show_all()
        elif choice == "3":
            show_subject_averages()
        elif choice == "4":
            top_and_bottom()
        elif choice == "5":
            weak_subjects()
        elif choice == "6":
            student_summary()
        elif choice == "7":
            class_summary()
        elif choice == "8":
            save_file()
#hi lol
#Bhavishya Kumar Garg
if __name__ == "__main__":
    main()
