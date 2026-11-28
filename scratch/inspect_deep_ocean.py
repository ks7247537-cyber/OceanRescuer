import glob
import re

for f in sorted(glob.glob('Assets/Resources/Levels/DeepOcean/*.asset')):
    with open(f) as fp:
        txt = fp.read()
    m_name = re.search(r'levelName:\s*(.*)', txt)
    m_diff = re.search(r'difficulty:\s*(.*)', txt)
    m_src = re.search(r'sourceCell:\s*\{x:\s*(\d+),\s*y:\s*(\d+)\}', txt)
    m_snk = re.search(r'sinkCell:\s*\{x:\s*(\d+),\s*y:\s*(\d+)\}', txt)
    has_b = 'boosters:' in txt and not bool(re.search(r'boosters:\s*\[\]', txt))
    has_l = 'oxygenLeaks:' in txt and not bool(re.search(r'oxygenLeaks:\s*\[\]', txt))
    has_t = 'tremors:' in txt and not bool(re.search(r'tremors:\s*\[\]', txt))
    has_v = 'valves:' in txt and not bool(re.search(r'valves:\s*\[\]', txt))
    has_g = 'gates:' in txt and not bool(re.search(r'gates:\s*\[\]', txt))
    name = m_name.group(1) if m_name else "?"
    src = m_src.groups() if m_src else "?"
    snk = m_snk.groups() if m_snk else "?"
    print(f"{f[-12:]} | {name:20s} | src={src} snk={snk} | V:{has_v} G:{has_g} B:{has_b} L:{has_l} T:{has_t}")
