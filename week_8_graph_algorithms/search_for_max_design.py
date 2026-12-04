def search(y, x, prev_y, prev_x, grid, size, count):
    if y == 0 or x == 0 or x == size - 1 or y == size - 1:
        return
    if grid[y][x] == ".":
        return

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    for dy, dx in directions:
        if prev_y != y + dy or prev_x != x + dx:
            if grid[y + dy][x + dx] == ".":
                return

    grid[y][x] = "."

    global best_count
    if count > best_count:
        best_count = count
        print("new record", count)
        print("\n".join("".join(row) for row in grid))

    for dy, dx in directions:
        search(y + dy, x + dx, y, x, grid, size, count + 1)

    grid[y][x] = "#"

def max_path_length(size):
    grid = [["#"] * size for _ in range(size)]

    for y in range(size):
        for x in range(size):
            search(y, x, y, x, grid, size, 0)
if __name__  == "__main__" :
    best_count = 0
    max_path_length(10)