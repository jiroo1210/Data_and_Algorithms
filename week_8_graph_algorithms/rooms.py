def count_rooms(grid: list[str]) -> int:
    # TODO return the number of rooms in the grid
    count = 0
    if not grid: 
        return count
    grid_copy = [list(row) for row in grid]
    height = len(grid_copy)
    width = len(grid_copy[0])

    for y in range(height):
        for x in range(width):
            if grid_copy[y][x] == ".":
                explore(grid_copy, y, x)
                count += 1
                
    return count

# variant from textbook

def explore(grid, y, x):
    if grid[y][x] != ".":
        return
    grid[y][x] = "X" # mark as visited

    explore(grid, y-1, x)
    explore(grid, y+1, x)
    explore(grid, y, x-1)
    explore(grid, y, x+1)

# model solution

"""
def count_rooms(grid):
    height = len(grid)
    width = len(grid[0])

    visited = [[False] * width for _ in range(height)]

    count = 0
    for y in range(height):
        for x in range(width):
            if grid[y][x] == "." and not visited[y][x]:
                count += 1
                find_room(y, x, grid, visited)

    return count

def find_room(y, x, grid, visited):
    if grid[y][x] == "#" or visited[y][x]:
        return
    visited[y][x] = True

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    for dy, dx in directions:
        find_room(y + dy, x + dx, grid, visited)
"""
if __name__ == "__main__":
    grid = ["########",
            "#.#..#.#",
            "#####..#",
            "#...#..#",
            "########"]
    print(count_rooms(grid)) # 4

    grid = ["########",
            "#......#",
            "#.####.#",
            "#......#",
            "########"]
    print(count_rooms(grid)) # 1

    grid = ["########",
            "######.#",
            "##.#####",
            "########",
            "########"]
    print(count_rooms(grid)) # 2