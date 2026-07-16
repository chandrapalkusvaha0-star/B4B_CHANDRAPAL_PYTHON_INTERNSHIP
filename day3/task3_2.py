students = [
    {"name": "Riya", "marks": 88},
    {"name": "Aman", "marks": 95},
    {"name": "Sara", "marks": 72}
]

topper = students[0]
for s in students:
    if s["marks"] > topper["marks"]:
        topper = s
