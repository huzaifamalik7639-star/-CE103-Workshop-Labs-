name = "Huzaifa Rizwan"
marks = [75, 80, 85, 90, 70]
total = sum(marks)
average = total / len(marks)
print("Student Name:", name)
print("Subject Marks:", marks)
print("Total Marks:", total)
print("Average Marks:", average)
if average >= 80:
    print("Grade: A")
elif average >= 70:
    print("Grade: B")
else:
    print("Grade: C")
