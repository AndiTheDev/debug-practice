def average_of_positives(numbers):
    total = 0
    count = 0
    for n in numbers:
        if n > 0:
            # print(n)
            total += n
            # print(total)
            count += 1
        # print(count)
    return total / count

print(average_of_positives([4, -2, 6, 0]))