import random
def create_grid(steps):
    # TODO return a grid with a path from A to B that takes exactly steps steps, or None if impossible
    # width & height at most 10
    # carve_path moves from 1 to 1 + 2*n < len(grid) - 1 = 9 at max
    # Therefore, carve_path only works til 7th, not 9th
    # len(1,3,5,7) * len(1,3,5,7) = 16 rooms 
    # 15 edges to connect the rooms
    # 31 "." cells needed -> (31-1) steps max
    if not steps or steps < 1 or steps >= 42:  
    # editted to reflect longest possible path of "snake"
        return None
    if steps <= 23:
        for _ in range(20):
            width = 10

            grid = [["#"] * width for _ in range(width)]

            carve_path(grid, 1, 1)

            end = check_path(grid, (1,1), steps)
            if end:
                grid[1][1] = "A"
                y,x = end
                grid[y][x] = "B"
                return ["".join(row) for row in grid]
    # above 23 steps
    if steps <= 38:
        return build_snake(steps)
    return build_from_max_path(steps)

    
def build_from_max_path(steps, time_limit_nodes=500_000):
    """Find an induced path of exact length `steps` (39-41) in an 8x8 interior."""
    if not (38 < steps < 42):
        return None

    n = 8
    target_len = steps + 1
    dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    visited = [[False] * n for _ in range(n)]
    adj_count = [[0] * n for _ in range(n)]
    path = []
    found_path = None
    nodes = 0

    def in_bounds(r, c):
        return 0 <= r < n and 0 <= c < n

    def count_reachable(curr_r, curr_c):
        seen = [[False] * n for _ in range(n)]
        stack = []

        for dr, dc in dirs:
            nr, nc = curr_r + dr, curr_c + dc
            if in_bounds(nr, nc) and not visited[nr][nc] and adj_count[nr][nc] == 1:
                seen[nr][nc] = True
                stack.append((nr, nc))

        count = 0
        while stack:
            r, c = stack.pop()
            count += 1
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if (
                    in_bounds(nr, nc)
                    and not visited[nr][nc]
                    and not seen[nr][nc]
                    and adj_count[nr][nc] == 0
                ):
                    seen[nr][nc] = True
                    stack.append((nr, nc))
        return count

    def onward_degree(r, c):
        deg = 0
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if in_bounds(nr, nc) and not visited[nr][nc] and adj_count[nr][nc] == 0:
                deg += 1
        return deg

    def dfs(r, c):
        nonlocal found_path, nodes
        if found_path is not None or nodes >= time_limit_nodes:
            return
        nodes += 1

        if len(path) == target_len:
            found_path = path.copy()
            return

        if len(path) + count_reachable(r, c) < target_len:
            return

        candidates = []
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if in_bounds(nr, nc) and not visited[nr][nc] and adj_count[nr][nc] == 1:
                candidates.append((onward_degree(nr, nc), nr, nc))
        candidates.sort()

        for _, nr, nc in candidates:
            visited[nr][nc] = True
            for dr, dc in dirs:
                ar, ac = nr + dr, nc + dc
                if in_bounds(ar, ac):
                    adj_count[ar][ac] += 1
            path.append((nr, nc))

            dfs(nr, nc)

            path.pop()
            for dr, dc in dirs:
                ar, ac = nr + dr, nc + dc
                if in_bounds(ar, ac):
                    adj_count[ar][ac] -= 1
            visited[nr][nc] = False

            if found_path is not None or nodes >= time_limit_nodes:
                return

    for sr in range(n // 2):
        for sc in range(sr, n // 2):
            visited[sr][sc] = True
            for dr, dc in dirs:
                ar, ac = sr + dr, sc + dc
                if in_bounds(ar, ac):
                    adj_count[ar][ac] += 1
            path.append((sr, sc))

            dfs(sr, sc)

            path.pop()
            for dr, dc in dirs:
                ar, ac = sr + dr, sc + dc
                if in_bounds(ar, ac):
                    adj_count[ar][ac] -= 1
            visited[sr][sc] = False

            if found_path is not None or nodes >= time_limit_nodes:
                break
        if found_path is not None or nodes >= time_limit_nodes:
            break

    if found_path is None:
        return None

    # found_path uses 0..7 coordinates, so +1 maps cleanly inside the 10x10 border
    grid = [["#"] * 10 for _ in range(10)]
    if steps == 41:
        sy, sx = found_path[0]
        ey, ex = found_path[-1]
        grid[sy][sx] = "A"
        grid[ey][ex] = "B"
        return ["".join(row) for row in grid]
    
    for i, (r, c) in enumerate(found_path):
        if i == 0:
            grid[r + 1][c + 1] = "A"
        elif i == steps:
            grid[r + 1][c + 1] = "B"
        else:
            grid[r + 1][c + 1] = "."

    return ["".join(row) for row in grid]

def build_snake(steps): # caps at steps 38
    grid = [["#"] * 10 for _ in range(10)]
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)] 
    # redesigned to turn pi/2 clockwise as progress
    idx = 0
    y,x = (1,1) # start
    grid[y][x] = "."
    path = [(y,x)]

    def can_forward(ny, nx): 
        if not(1 <= ny < 9) or not (1<= nx < 9):
            return False
        if grid[ny][nx] != "#": # if not wall
            return False
        for dy, dx in directions:
            fy, fx = ny + dy, nx + dx
            if (fy, fx) != (y ,x) and grid[fy][fx] == ".":
                # not to go back
                return False
        return True
    while len(path) -1 < steps:
        dy, dx = directions[idx]
        if can_forward(y + dy,x + dx):
            y += dy
            x += dx
            grid[y][x] = "."
            path.append((y,x))
        else:
            idx = (idx + 1) % 4 # next index
            dy, dx = directions[idx]
            if not can_forward(y + dy, x + dx):
                return None

    #start & End
    ay, ax = path[0]
    by, bx = path[-1]
    grid[ay][ax] = "A"
    grid[by][bx] = "B"

    return ["".join(row) for row in grid]

#  variant from stars.py assignment
def carve_path(grid,y,x):
    if not (0 < y < len(grid)-1) or not (0 < x < len(grid[0])-1): # out of bound
        return
    grid[y][x] = "."
    # need to make sure there are at least 2 walls between the current cell and the next cell, so we can carve a path
    directions = [(2, 0), (-2, 0), (0, 2), (0, -2)] # for lookout
    random.shuffle(directions)
    for dy, dx in directions:
        ny, nx = y + dy, x + dx
        if 0 < ny < len(grid)-1 and 0 < nx < len(grid[0])-1 and grid[ny][nx] == "#":
            # do not touch the outer walls
            grid[y + dy//2][x + dx//2] = "."
            # for the actual carving, back to 1 step
            # corridor carved, now carve the next cell
            carve_path(grid, ny, nx)

def check_path(grid, start, steps):
    # TODO check if there is enough room to carve a path with length of {steps} from start, return the end point if possible, else None
    # for convenience, we can assume that the start point is always a valid point in the grid, (1,1) for example
    
    node = [start]
    visited = {start} # set() unpacks tuple
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    # rather than recursive function, run loops
    
    for _ in range(steps):
        next_node = [] 
        for y,x in node: # assume tuples in node
            for dy, dx in directions:
                ny, nx = y + dy, x + dx
                if (0 < ny < len(grid) -1 ) and (0 < nx < len(grid[0])-1):
                    if grid[ny][nx] == "." and (ny, nx) not in visited:
                        visited.add((ny,nx))
                        next_node.append((ny,nx))
            
        if not next_node:
            return None
        node = next_node
    
    return node[0] # end point
    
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
