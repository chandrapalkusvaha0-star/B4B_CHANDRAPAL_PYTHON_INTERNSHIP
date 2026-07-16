employees = {
    "Riya": 75000,
    "Aman": 120000,
    "Sara": 60000,
    "John": 95000,
    "Kiran": 110000
}

sorted_emps = dict(sorted(employees.items(), key=lambda x: x[1], reverse=True))

print("Top 3 highest paid:")
for i, (name, salary) in enumerate(sorted_emps.items()):
    if i >= 3:
        break
    print(f"{name}: {salary}")