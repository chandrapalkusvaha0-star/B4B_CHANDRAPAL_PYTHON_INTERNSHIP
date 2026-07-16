def marks_summary(marks):
    lowest = min(marks)
    highest = max(marks)
    average = sum(marks) / len(marks)
    return lowest, highest, average # tuple

student_marks = [88, 95, 72, 65, 100, 54, 79]

low, high, avg = marks_summary(student_marks) # unpacking
print("Lowest:", low, "Highest:", high, "Average:", round(avg, 2))