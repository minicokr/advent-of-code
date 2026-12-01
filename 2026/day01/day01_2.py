from collections import Counter

def threeLeastCommon(nums):
    count = Counter(nums)
    
    most_common = count.most_common()

    product = 1

    for num, _ in most_common[-3:]:
        product *= num

    return product

with open('input2.txt', 'r') as file:
    lines = [int(line.strip()) for line in file.readlines()]

answer = threeLeastCommon(lines)
print(answer)
