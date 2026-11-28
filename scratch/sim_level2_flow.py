with open('Assets/Resources/Levels/CoralReef/Level_02.asset', 'r', encoding='utf-8') as f:
    text = f.read()

import re

pipe_types = [int(x) for x in re.findall(r'pipeTypes:\n(.*?)(?=\n  [a-zA-Z]|\Z)', text, re.DOTALL)[0].split() if x != '-']
init_rot = [int(x) for x in re.findall(r'initialRotations:\n(.*?)(?=\n  [a-zA-Z]|\Z)', text, re.DOTALL)[0].split() if x != '-']
sol_rot = [int(x) for x in re.findall(r'solutionRotations:\n(.*?)(?=\n  [a-zA-Z]|\Z)', text, re.DOTALL)[0].split() if x != '-']

cols = 9
rows = 5
source = (0, 1)
sink = (8, 1)

# Pipe base openings: 0=Up, 1=Right, 2=Down, 3=Left
# Straight (0): Right & Left (False, True, False, True)
# Elbow (1): Down & Left (False, False, True, True)
base_openings = {
    0: [False, True, False, True],
    1: [False, False, True, True],
    2: [True, True, False, True],
    3: [True, True, True, True]
}

def has_opening(ptype, rot, direction):
    if ptype == -1: return False
    base = base_openings[ptype]
    adjusted = (direction - rot + 4) % 4
    return base[adjusted]

# 0=Up, 1=Right, 2=Down, 3=Left
DX = [0, 1, 0, -1]
DY = [1, 0, -1, 0]
Opposite = [2, 3, 0, 1]

def run_bfs(rotations):
    visited = [[False]*rows for _ in range(cols)]
    queue = [source]
    visited[source[0]][source[1]] = True
    parent = {}

    reached_sink = False

    while queue:
        cx, cy = queue.pop(0)
        c_type = pipe_types[cx + cy * cols]
        c_rot = rotations[cx + cy * cols]
        if c_type == -1: continue

        for direction in range(4):
            if not has_opening(c_type, c_rot, direction):
                continue
            nx = cx + DX[direction]
            ny = cy + DY[direction]
            if nx < 0 or nx >= cols or ny < 0 or ny >= rows:
                continue
            if visited[nx][ny]:
                continue
            n_type = pipe_types[nx + ny * cols]
            n_rot = rotations[nx + ny * cols]
            if n_type == -1:
                continue
            if not has_opening(n_type, n_rot, Opposite[direction]):
                continue

            visited[nx][ny] = True
            parent[(nx, ny)] = (cx, cy)
            queue.append((nx, ny))

            if nx == sink[0] and ny == sink[1]:
                reached_sink = True

    return reached_sink, parent

# Test with solutionRotations
reached_sink, parent = run_bfs(sol_rot)
print("With solutionRotations: Reached Sink =", reached_sink)
if reached_sink:
    curr = sink
    path = []
    while curr != source:
        path.append(curr)
        curr = parent[curr]
    path.append(source)
    path.reverse()
    print("Path:", path)
else:
    print("Why did solutionRotations fail? Let's check each step along the intended path!")
    # Intended path: (0, 1) -> (1, 1) -> (2, 1) -> (2, 2) -> (3, 2) -> (4, 2) -> (5, 2) -> (6, 2) -> (6, 1) -> (7, 1) -> (8, 1)
    intended = [(0, 1), (1, 1), (2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (6, 1), (7, 1), (8, 1)]
    for i in range(len(intended) - 1):
        p1 = intended[i]
        p2 = intended[i+1]
        t1 = pipe_types[p1[0] + p1[1] * cols]
        r1 = sol_rot[p1[0] + p1[1] * cols]
        t2 = pipe_types[p2[0] + p2[1] * cols]
        r2 = sol_rot[p2[0] + p2[1] * cols]
        
        # find direction p1 -> p2
        dx = p2[0] - p1[0]
        dy = p2[1] - p1[1]
        dir_idx = -1
        for d in range(4):
            if DX[d] == dx and DY[d] == dy:
                dir_idx = d
                break
        
        o1 = has_opening(t1, r1, dir_idx)
        o2 = has_opening(t2, r2, Opposite[dir_idx])
        print(f"Step {p1} -> {p2} (dir {dir_idx}): {p1} open={o1}, {p2} open={o2} -> Connect: {o1 and o2}")
