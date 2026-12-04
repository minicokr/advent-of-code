def getDirections(k):
    return [
        [0, 0],
        [k, 0],
        [0, k],
        [k, k]
    ]
            

def getTotalMaps(grid):
    m = len(grid)
    n = len(grid[0])
    maps = 0

    for i in range(m - 1):
        for j in range(n - 1):
            map_len = 1

            while max(i, j) + map_len < min(m, n):
                directions = getDirections(map_len)

                edges = 0
                for dx, dy in directions:
                    if grid[i + dx][j + dy] == '#':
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
