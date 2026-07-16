students = [("Riya", 88), ("Aman", 95), ("Sara", 72)]

students.sort(key=lambda x: x[1], reverse=True) # or sorted(students, key=lambda x: x[1], reverse=True)
print(students)
# [('Aman', 95), ('Riya', 88), ('Sara', 72)]