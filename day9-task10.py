# Create a class Counter.
# Requirements:
# Initialize with start and end.
# Implement:
# ● __iter__()
# ● __next__()
# Task:
# Use in loop:
# for i in Counter(1, 5):
# print(i)
# Expected Output:
# 1
# 2
# 3
# 4
# 5

# Create a class Counter
class Counter:
    
    def __init__(self, start, end):
        self.start = start
        self.end = end
        self.current = start

    # Return the iterator object itself
    def __iter__(self):
        return self

    # Return next value
    def __next__(self):
        if self.current <= self.end:
            value = self.current
            self.current += 1
            return value
        else:
            raise StopIteration


# Use in loop
for i in Counter(1, 5):
    print(i)
