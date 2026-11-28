with open("Assets/Resources/Levels/CoralReef/Level_06.asset", "r", encoding="utf-8") as f:
    text = f.read()

import re
types = [int(x) for x in re.findall(r'- (-?\d+)', text[text.find('pipeTypes:'):text.find('initialRotations:')])]
rots = [int(x) for x in re.findall(r'- (-?\d+)', text[text.find('initialRotations:'):text.find('solutionRotations:')])]

type_names = {-1: '.', 0: 'S', 1: 'E', 2: 'T', 3: 'X'}
for r in reversed(range(5)):
    cells = []
    for c in range(9):
        t = types[r*9 + c]
        if t != -1:
            cells.append(type_names[t] + ":" + str(rots[r*9 + c]))
        else:
            cells.append(" . ")
    print("Row " + str(r) + ": " + " ".join(cells))
