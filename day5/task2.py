class Counter:
    total_objects = 0 # class attribute

    def __init__(self):
        Counter.total_objects += 1

    @classmethod
    def get_total(cls):
        return cls.total_objects

for _ in range(5):
    c = Counter()

print("Total Counter objects created:", Counter.get_total())