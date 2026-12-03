def count_patterns(grid):
    # TODO return the number of patterns in the grid
    if not grid:
        return 0
    height = len(grid)
    width = len(grid[0])
    visited = [[False] * width for _ in range(height)]
    constellations = set()
    
    # now checks diagonals
    for y in range(height):
        for x in range(width):
            if grid[y][x] == "*" and not visited[y][x]:
                grouped = []
                explore(grid, y, x, visited, grouped)
                # normalize the coordinates to make them relative to the first point
                min_y = min(coord[0] for coord in grouped)
                min_x = min(coord[1] for coord in grouped)
                normalized_grouped = [(y - min_y, x - min_x) for y, x in grouped]
                constellations.add(tuple(sorted(normalized_grouped)))
    # question says if same pattern appears in different places, it counts as two patterns
    # but the examples says the opposite, so I will follow the examples

    return len(constellations)

def explore(grid, y, x, visited, grouped):
    if y<0 or y>=len(grid) or x<0 or x>=len(grid[0]):
        return
    if visited[y][x] or grid[y][x] != "*":
        return
    visited[y][x] = True
    grouped.append((y, x))
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)]
    for dy, dx in directions:
        explore(grid, y + dy, x + dx, visited, grouped)

# model solution

"""
def count_patterns(grid):
    height = len(grid)
    width = len(grid[0])

    visited = [[False] * width for _ in range(height)]

    patterns = set()

    for y in range(height):
        for x in range(width):
            if grid[y][x] == "*" and not visited[y][x]:
                pattern = []
                find_pattern(y, x, grid, visited, pattern)
                pattern = [(py - y, px - x) for py, px in pattern]
                patterns.add(tuple(sorted(pattern)))

    return len(patterns)

def find_pattern(y, x, grid, visited, pattern):
    if y < 0 or x < 0 or y >= len(grid) or x >= len(grid[0]):
        return
    if grid[y][x] != "*" or visited[y][x]:
        return

    visited[y][x] = True
    pattern.append((y, x))

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1),
                  (1, 1), (-1, 1), (1, -1), (-1, -1)]
    for dy, dx in directions:
        find_pattern(y + dy, x + dx, grid, visited, pattern)
"""
if __name__ == "__main__":
    grid = ["..*..*..",
            "**.....*",
            ".....**.",
            "...*....",
            ".**....*"]
    print(count_patterns(grid)) # 2

    grid = ["....*..*",
            "*.......",
            "......*.",
            "..*.....",
            "......*."]
    print(count_patterns(grid)) # 1

    grid = ["***.*.**",
            ".*..*..*",
            ".*.***..",
            ".......*",
            "......**"]
    print(count_patterns(grid)) # 4

    grid = ["***.***.",
            "..*...*.",
            "**..**..",
            "..*...*.",
            "**..**.."]
    print(count_patterns(grid)) # 1