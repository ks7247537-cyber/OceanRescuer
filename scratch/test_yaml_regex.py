import re

txt = """  valves:
  - gridPos: {x: 4, y: 2}
    valveType: OnOff
    isInitiallyOpen: false
    allowedDirection: 1
  gates:
  - gridPos: {x: 4, y: 2}
    gateType: BreakableRock
  obstacles: []
"""

pat = r'(?m)^  valves:.*?(?=\n  [a-zA-Z]\w*:|\n---|\Z)'
m = re.search(pat, txt, re.DOTALL)
print("Matched section:")
print(repr(m.group(0) if m else None))
