numbers = [10, 20, 5, 40, 35, 50]
first = second = float("-inf")
for n in numbers:
    if n > first:
        second = first
        first = n
    elif n > second and n != first:
        second = n
print("Second Highest:", second)
