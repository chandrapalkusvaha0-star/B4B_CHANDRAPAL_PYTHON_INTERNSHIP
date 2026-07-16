nums = [12, 45, 67, 23, 89, 34, 89, 10]

largest = second = float('-inf')
for n in nums:
    if n > largest:
        second = largest
        largest = n
    elif n > second and n!= largest:
        second = n

print("Second largest:", second)