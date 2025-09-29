numbers = [12, 7, 19, 3, 25, 1, 15]
smallest = numbers[0]
for n in numbers:
    if n < smallest:
        smallest = n
print("Smallest Number:", smallest)
