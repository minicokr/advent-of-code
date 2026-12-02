from collections import Counter

# roygbv
colors = {'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5, 'r': 0}


def rearrange(s):
    count = Counter(s)

    rearranged_s = ''
    for color in colors.keys():
        if color in count:
            rearranged_s = color * count[color] + rearranged_s

    return rearranged_s


def getDistance(s):
    cur_pos = 0
    total_distance = 0

    for c in s:
        pos = colors.get(c)

        if pos == cur_pos:
            dist = 6
        else:
            dist = (pos - cur_pos + 6) % 6

        total_distance += dist
        cur_pos = pos

    return total_distance

with open('input4.txt', 'r') as file:
    s = file.readline().strip()

s = rearrange(s)
answer = getDistance(s)
print(answer)
