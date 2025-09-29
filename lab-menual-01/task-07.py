numbers = [2, 5, 8, 11, 14, 21, 33]
even_sum = 0
odd_sum = 0
for n in numbers:
    if n % 2 == 0:
        even_sum += n
    else:
        odd_sum += n
print("Even Sum:", even_sum)
print("Odd Sum:", odd_sum)
