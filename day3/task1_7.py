employees = ["Riya", "Aman", "Sara", "John"]
salaries = [50000, 75000, 60000, 55000]

for name, salary in zip(employees, salaries):
    print(f"{name}: {salary}")