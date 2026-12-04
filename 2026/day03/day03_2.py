def getDirections(a, b):
    return [
        [0, 0],
        [a, b],
        [a + b, b - a],
        [b, - a]
    ]
            

def getTotalMaps(grid):
    m = len(grid)
    n = len(grid[0])
    maps = 0

    map_len = 1
    while map_len < min(m, n):
        for k in range(map_len):
            directions = getDirections(k, map_len - k)

            for i in range(m - 1):
                for j in range(n - 1):
                    edges = 0
                    for dx, dy in directions:
                        if 0 <= i + dx < m and 0 <= j + dy < n and grid[i + dx][j + dy] == '#':
                            edges += 1
                        else:
                            break

                    if edges == 4:
                        maps += 1
                
        map_len += 1

    return maps


with open('input7.txt', 'r') as file:
    grid = [line.strip() for line in file.readlines()]

answer = getTotalMaps(grid)
print(answer)
