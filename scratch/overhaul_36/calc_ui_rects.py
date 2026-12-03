import re, os

def calc_rects(sc):
    raw = open(os.path.join('Assets/Scenes', sc), encoding='utf-8').read()
    by_id = {d.splitlines()[0].split('&')[-1].strip(): d for d in raw.split('--- !u!')[1:]}

    rts = {}
    gos = {}
    btns = {}
    for fid, d in by_id.items():
        if d.startswith('1 '):
            nm = re.search(r'm_Name:\s*(.*)', d).group(1).strip()
            act = int(re.search(r'm_IsActive:\s*(\d)', d).group(1))
            gos[fid] = {'name': nm, 'act': act}
        elif d.startswith('224 '):
            def vec2(k):
                m = re.search(rf'{k}:\s*\{{x:\s*([^,]+),\s*y:\s*([^}}]+)\}}', d)
                return (float(m.group(1)), float(m.group(2))) if m else (0.0, 0.0)
            go_id = re.search(r'm_GameObject:\s*\{fileID:\s*(\d+)\}', d).group(1)
            father = re.search(r'm_Father:\s*\{fileID:\s*(\d+)\}', d).group(1)
            sc_m = re.search(r'm_LocalScale:\s*\{x:\s*([^,]+),\s*y:\s*([^,]+)', d)
            lscale = (float(sc_m.group(1)), float(sc_m.group(2))) if sc_m else (1.0, 1.0)
            rts[fid] = {
                'go': go_id, 'father': father,
                'amin': vec2('m_AnchorMin'), 'amax': vec2('m_AnchorMax'),
                'apos': vec2('m_AnchoredPosition'), 'sdel': vec2('m_SizeDelta'),
                'pivot': vec2('m_Pivot'), 'scale': lscale
            }
        elif 'm_OnClick:' in d:
            go_id = re.search(r'm_GameObject:\s*\{fileID:\s*(\d+)\}', d).group(1)
            tg_m = re.search(r'm_TargetGraphic:\s*\{fileID:\s*(\d+)\}', d)
            tg_id = tg_m.group(1) if tg_m else '0'
            ray = '?'
            if tg_id in by_id:
                rm = re.search(r'm_RaycastTarget:\s*(\d)', by_id[tg_id])
                ray = rm.group(1) if rm else '?'
            btns[go_id] = ray

    cache = {}
    def get_world_rect(rt_id):
        if rt_id in cache:
            return cache[rt_id]
        r = rts[rt_id]
        if r['father'] == '0' or r['father'] not in rts:
            res = (0.0, 0.0, 1920.0, 1080.0)
            cache[rt_id] = res
            return res
        px0, py0, px1, py1 = get_world_rect(r['father'])
        pw, ph = px1 - px0, py1 - py0
        ax0, ay0 = px0 + r['amin'][0] * pw, py0 + r['amin'][1] * ph
        ax1, ay1 = px0 + r['amax'][0] * pw, py0 + r['amax'][1] * ph
        w = (ax1 - ax0) + r['sdel'][0]
        h = (ay1 - ay0) + r['sdel'][1]
        piv_anchor_x = ax0 + r['pivot'][0] * (ax1 - ax0)
        piv_anchor_y = ay0 + r['pivot'][1] * (ay1 - ay0)
        piv_world_x = piv_anchor_x + r['apos'][0]
        piv_world_y = piv_anchor_y + r['apos'][1]
        x0 = piv_world_x - r['pivot'][0] * w * r['scale'][0]
        x1 = piv_world_x + (1.0 - r['pivot'][0]) * w * r['scale'][0]
        y0 = piv_world_y - r['pivot'][1] * h * r['scale'][1]
        y1 = piv_world_y + (1.0 - r['pivot'][1]) * h * r['scale'][1]
        res = (x0, y0, x1, y1)
        cache[rt_id] = res
        return res

    print(f'\n=== RECTS AT 1920x1080: {sc} ===')
    btn_rects = []
    for rt_id, r in rts.items():
        g = gos.get(r['go'], {})
        if r['go'] in btns:
            x0, y0, x1, y1 = get_world_rect(rt_id)
            f_rt = r['father']
            f_nm = gos.get(rts[f_rt]['go'], {}).get('name', '?') if f_rt in rts else 'ROOT'
            clip = []
            if x0 < -1: clip.append(f'L={x0:.0f}')
            if y0 < -1: clip.append(f'B={y0:.0f}')
            if x1 > 1921: clip.append(f'R={x1:.0f}')
            if y1 > 1081: clip.append(f'T={y1:.0f}')
            cs = ' CLIP(' + ','.join(clip) + ')' if clip else ''
            print(f"  BTN {f_nm}/{g.get('name')} (act={g.get('act')}, tg_ray={btns[r['go']]}, piv={r['pivot']}): [{x0:.0f}..{x1:.0f}, {y0:.0f}..{y1:.0f}] w={x1-x0:.0f} h={y1-y0:.0f}{cs}")
            btn_rects.append((f_nm, g.get('name'), r['father'], x0, y0, x1, y1))

    for i in range(len(btn_rects)):
        for j in range(i+1, len(btn_rects)):
            a = btn_rects[i]; b = btn_rects[j]
            if a[2] == b[2]:
                ox = min(a[5], b[5]) - max(a[3], b[3])
                oy = min(a[6], b[6]) - max(a[4], b[4])
                if ox > 2 and oy > 2:
                    print(f'  !! SIBLING OVERLAP: {a[0]}/{a[1]} vs {b[0]}/{b[1]} overlap={ox:.0f}x{oy:.0f}')

for sc in ['MainMenuScene.unity', 'WorldSelectionScene.unity', 'LevelSelectionScene.unity', 'GameplayScene.unity']:
    calc_rects(sc)
