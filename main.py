name = input("Enter student name: ")

marks = []

for i in range(1, 6):
    while True:
        try:
            mark = float(input(f"Enter subject {i} marks (0-100): "))
            if 0 <= mark <= 100:
                marks.append(mark)
                break
            print("Please enter a mark between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")

total = sum(marks)
percentage = total / 5

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "Fail"

print("\n--- STUDENT RESULT ---")
print("Name:", name)
print("Total Marks:", total, "/ 500")
print("Percentage:", percentage, "%")
print("Grade:", grade)
