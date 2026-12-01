from collections import Counter

def threeMostCommon(nums):
    count = Counter(nums)
    
    three_most_common = count.most_common(3)

    product = 1

    for num, _ in three_most_common:
        product *= num

    return product

with open('input2.txt', 'r') as file:
    lines = [int(line.strip()) for line in file.readlines()]

answer = threeMostCommon(lines)
print(answer)
