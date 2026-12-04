def getTotalMaps(grid):
    m, n = len(grid), len(grid[0])

    rows = []
    for row in grid:
        mask = 0

        for j, cell in enumerate(row):
            if cell == '#':
                mask |= 1 << j

        rows.append(mask)
        
    maps = 0

    for length in range(1, min(m, n)):
        for a in range(length):
            b = length - a
            # directions: (0, 0), (a, b), (length, b - a), (b, -a)

            for i in range(0, m - length):
                candidates = rows[i]

                # check (a, b)
                candidates &= rows[i + a] >> b

                # check (length, b - a)
                dy = b - a
                if dy >= 0:
                    candidates &= rows[i + length] >> dy
                else:
                    candidates &= rows[i + length] << (-dy)

                # check (b, -a)
                candidates &= rows[i + b] << a

                # valid range of grids
                candidates &= (1 << n) - 1

                maps += candidates.bit_count()

    return maps


with open('input7.txt', 'r') as file:
    grid = [line.strip() for line in file]

answer = getTotalMaps(grid)
print(answer)
