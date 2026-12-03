def find_route(grid):
    # TODO return the length of the shortest path from A to B in the grid, or None if no path exists
    if not grid:
        return None
    grid_copy = [list(row) for row in grid]
    height = len(grid_copy)
    width = len(grid_copy[0])

    # find the coordinates of A and B
    start = None
    for y in range(height):
        for x in range(width):
            if grid_copy[y][x] == "A":
                start = (y, x)
                break
    # don't need to find B, we can just check for it while exploring
    if not start:
        return None
    
    distances = {start:0}
    queue = [start]
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    for y, x in queue:
        if grid_copy[y][x] == "B":
            return distances[(y,x)]
        for dy, dx in directions:
            ny, nx = y + dy, x + dx
            if 0 <= ny < height and 0 <= nx < width:            
                if grid_copy[ny][nx] != "#" and (ny,nx) not in distances:
                    distances[(ny,nx)] = distances[(y,x)] + 1
                    queue.append((ny,nx))

    return None

# explore from last assginment is more complicated to change

# model solution

"""
def find_route(grid):
    height = len(grid)
    width = len(grid[0])

    for y in range(height):
        if "A" in grid[y]:
            start_y = y
            start_x = grid[y].index("A")

    visited = set()
    queue = [(start_y, start_x, 0)]
    visited.add((start_y, start_x))

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    for y, x, steps in queue:
        if grid[y][x] == "B":
            return steps
        for dy, dx in directions:
            new_y = y + dy
            new_x = x + dx
            if grid[new_y][new_x] != "#" and (new_y, new_x) not in visited:
                queue.append((new_y, new_x, steps + 1))
                visited.add((new_y, new_x))

    return None
"""
    
if __name__ == "__main__":
    grid = ["########",
            "#.#.B..#",
            "#A#.##.#",
            "#......#",
            "########"]
    print(find_route(grid)) # 6

    grid = ["########",
            "#B#...A#",
            "#.#.##.#",
            "#......#",
            "########"]
    print(find_route(grid)) # 9

    grid = ["########",
            "####..B#",
            "#.A#.#.#",
            "#..#...#",
            "########"]
    print(find_route(grid)) # None