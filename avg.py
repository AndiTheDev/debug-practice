def average_of_positives(numbers):
    total = 0
    count = 0
    for n in numbers:
        if n > 0:
            total += n
        count += 1
    return total / count

print(average_of_positives([4, -2, 6, 0]))