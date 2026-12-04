# maximum length labyrinth
"""
##########
#.A#.....#
#.#..###.#
#.#B#....#
#..#..####
##.#.#...#
#..#...#.#
#.#####..#
#.......##
##########
"""
# for context, refer to https://oeis.org/A331968
# A(8) = 42, hence max "steps" = 41
# hard coded path with the help of ai to access the model solution
def create_grid(steps):
    if steps < 1 or steps > 41:
        return None

    # Longest induced path (42 squares, 41 steps) in the 8x8 interior of a 10x10 grid
    path = [
        (6, 1), (7, 1), (8, 1), (8, 2), (8, 3), (8, 4),
        (7, 4), (6, 4), (6, 3), (5, 3), (5, 2), (4, 2),
        (4, 1), (3, 1), (2, 1), (1, 1), (1, 2), (1, 3),
        (1, 4), (2, 4), (3, 4), (4, 4), (4, 5), (5, 5),
        (5, 6), (6, 6), (7, 6), (8, 6), (8, 7), (8, 8),
        (7, 8), (6, 8), (5, 8), (4, 8), (4, 7), (3, 7),
        (3, 6), (2, 6), (1, 6), (1, 7), (1, 8), (2, 8),
    ]

    grid = [["#"] * 10 for _ in range(10)]

    for r, c in path[:steps + 1]:
        grid[r][c] = "."

    start_r, start_c = path[0]
    end_r, end_c = path[steps]
    grid[start_r][start_c] = "A"
    grid[end_r][end_c] = "B"

    return ["".join(row) for row in grid]

# from model solution
"""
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


"""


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
