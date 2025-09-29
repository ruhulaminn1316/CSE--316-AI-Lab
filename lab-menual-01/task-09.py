total = 0
for n in range(50, 101):
    if n % 3 == 0 and n % 5 != 0:
        total += n
print("Sum:", total)
