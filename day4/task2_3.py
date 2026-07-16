def make_counter():
    count = 0
    def counter():
        nonlocal count
        count += 1
        return count
    return counter

counter1 = make_counter()
counter2 = make_counter()

counter1(); counter1() # called 2 times
counter2(); counter2(); counter2() # called 3 times

print("Counter1:", counter1()) # 3
print("Counter2:", counter2()) # 4
# They are independent, each keeps its own count