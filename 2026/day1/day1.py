from collections import Counter
from math import prod

with open("input.txt", "r") as file:
    numbers = [int(line.strip()) for line in file if line.strip()]

frequency = Counter(numbers)

# Get the three most frequent numbers
top_three = frequency.most_common(3)

# Multiply the numbers, not their frequencies
result_top = prod(number for number, count in top_three)


print("Top three:", top_three)
print("Product (top):", result_top)

# Part 2: Get the three least frequent numbers
bottom_three = frequency.most_common()[:-4:-1]
result_bottom = prod(number for number, count in bottom_three)
print("Bottom three:", bottom_three)
print("Product (bottom):", result_bottom)