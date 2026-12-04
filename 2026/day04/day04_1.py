def getTotalInstructions(line):
    n = len(line)

    for k in range(1, n + 1):
        pattern = [None] * k
        valid = True

        for i, c in enumerate(line):
            if c == '?':
                continue

            pos = i % k

            if pattern[pos] is None:
                pattern[pos] = c
            elif pattern[pos] != c:
                valid = False
                break
        
        if valid:
            return k

    return n


answer = 0
with open('input2.txt', 'r') as file:
    for line in file:
        answer += getTotalInstructions(line.strip())

print(answer)

