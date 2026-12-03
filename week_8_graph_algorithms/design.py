import random
def create_grid(steps):
    # TODO return a grid with a path from A to B that takes exactly steps steps, or None if impossible
    # width & height at most 10
    if not steps or steps < 1:
        return None
    width = steps // 2 - 1
    grid = [["#"] * width for _ in range(width)]

    carve_path(grid, 1, 1)
    return ["".join(row) for row in grid]
    

#  variant from stars.py assignment
def carve_path(grid,y,x):
    if not (0 < y < len(grid)-1) and not (0 < x < len(grid[0])-1):
        return
    grid[y][x] = "."
    # need to carve the wall in between the current cell and the next cell
    directions = [(2, 0), (-2, 0), (0, 2), (0, -2)]
    random.shuffle(directions)
    for dy, dx in directions:
        ny, nx = y + dy, x + dx
        if 0 < ny < len(grid)-1 and 0 < nx < len(grid[0])-1 and grid[ny][nx] == "#":
            # do not touch the outer walls
            grid[y + dy//2][x + dx//2] = "."
            # for the actual carving, direction is back to 1 step
            # corridor carved, now carve the next cell
            carve_path(grid, ny, nx)

def find_path
    
if __name__ == "__main__":
    grid = create_grid(5)
    print("\n".join(grid))
    # ########
    # #.#B...#
    # #.#.##.#
    # #.....A#
    # ########

    grid = create_grid(10)
    print("\n".join(grid))
    # ########
    # #.#A...#
    # #.####.#
    # #B.....#
    # #.####.#
    # #......#
    # ########

    grid = create_grid(42)
    print(grid) # None
