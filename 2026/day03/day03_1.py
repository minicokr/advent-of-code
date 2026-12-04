def getTotalMaps(grid):
    m = len(grid)
    n = len(grid[0])
    maps = 0

    for i in range(m - 1):
        for j in range(n - 1):
            map_len = 1

            while max(i, j) + map_len < min(m, n):
                if grid[i][j] == '#' and grid[i + map_len][j] == '#' and grid[i][j + map_len] == '#' and grid[i + map_len][j + map_len] == '#':
                    maps += 1
                map_len += 1

    return maps


with open('input7.txt', 'r') as file:
    grid = [line.strip() for line in file.readlines()]

answer = getTotalMaps(grid)
print(answer)
