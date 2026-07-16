import random
nums = [random.randint(1, 100) for _ in range(15)]
print("Original:", nums)

unique = []
for n in nums:
    if n not in unique:
        unique.append(n)

print("Without duplicates:", unique)
