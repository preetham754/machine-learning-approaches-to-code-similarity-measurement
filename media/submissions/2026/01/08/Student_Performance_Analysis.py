# Student Performance Analysis

def calculate_grade(avg):
    if avg >= 85:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 55:
        return "C"
    else:
        return "Fail"

students = []

n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\nEnter details for Student {i+1}")
    name = input("Name: ")
    marks = []

    for j in range(3):
        mark = float(input(f"Enter mark {j+1}: "))
        marks.append(mark)

    total = sum(marks)
    average = total / 3
    grade = calculate_grade(average)

    students.append({
        "name": name,
        "total": total,
        "average": average,
        "grade": grade
    })

# Display all students
print("\n--- Student Report ---")
for s in students:
    print(f"{s['name']} | Total: {s['total']} | Avg: {s['average']:.2f} | Grade: {s['grade']}")

# Find top performer
topper = max(students, key=lambda x: x["total"])
print(f"\n🏆 Top Performer: {topper['name']} with {topper['total']} marks")
