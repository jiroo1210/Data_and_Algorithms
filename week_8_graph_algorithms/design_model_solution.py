def create_grid(steps):
    if steps >= 42:
        return None

    size = 10
    path = "LDDDRDDLDDRRRRRRURUULLDLLUURURRRUULLLLDLD"
    y, x = 1, 2

    grid = [["#"] * size for _ in range(size)]
    grid[y][x] = "A"

    for step in path[:steps]:
        if step == "U": y -= 1
        if step == "D": y += 1
        if step == "L": x -= 1
        if step == "R": x += 1
        grid[y][x] = '.'

    grid[y][x] = "B"

    return ["".join(line) for line in grid]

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

    grid = create_grid(39)
    print("\n".join(grid))

    grid = create_grid(41)
    print("\n".join(grid))
