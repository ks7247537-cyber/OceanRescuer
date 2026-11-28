with open('Assets/Resources/Levels/CoralReef/Level_02.asset', 'r', encoding='utf-8') as f:
    text = f.read()

import re

pipe_types = [int(x) for x in re.findall(r'pipeTypes:\n(.*?)(?=\n  [a-zA-Z]|\Z)', text, re.DOTALL)[0].split() if x != '-']
init_rot = [int(x) for x in re.findall(r'initialRotations:\n(.*?)(?=\n  [a-zA-Z]|\Z)', text, re.DOTALL)[0].split() if x != '-']
sol_rot = [int(x) for x in re.findall(r'solutionRotations:\n(.*?)(?=\n  [a-zA-Z]|\Z)', text, re.DOTALL)[0].split() if x != '-']

cols = 9
rows = 5

print(f"Total tiles: {len(pipe_types)}")
print("Pipe types grid (y from 4 down to 0):")
# In Unity 2D grids, usually index = x + y * cols OR y + x * rows. Let's check how GridManager indexes!
for y in range(rows - 1, -1, -1):
    row_types = [pipe_types[x + y * cols] for x in range(cols)]
    print(f"y={y}: {row_types}")

print("\nSolution rotations grid:")
for y in range(rows - 1, -1, -1):
    row_rots = [sol_rot[x + y * cols] for x in range(cols)]
    print(f"y={y}: {row_rots}")
