import glob, os, re

for world in ['CoralReef', 'DeepOcean', 'LostCity']:
    for f in sorted(glob.glob(f'Assets/Resources/Levels/{world}/*.asset')):
        with open(f, 'r', encoding='utf-8') as fp:
            txt = fp.read()
        
        m_pts = re.search(r'pipeTypes:\n((?:\s*-\s*[-\d]+\n)+)', txt)
        if not m_pts:
            continue
        
        pts = []
        for line in m_pts.group(1).splitlines():
            line = line.strip()
            if line.startswith('-'):
                val_str = line[1:].strip()
                pts.append(int(val_str))
        
        all_objs = re.findall(r'gridPos:\s*\{x:\s*(\d+),\s*y:\s*(\d+)\}', txt)
        orphans = []
        for x_s, y_s in all_objs:
            gx, gy = int(x_s), int(y_s)
            idx = gy * 9 + gx
            if idx < 0 or idx >= len(pts) or pts[idx] < 0:
                orphans.append((gx, gy))
        if orphans:
            print(f'{world}/{os.path.basename(f)} has ORPHAN mechanics at: {orphans}')
