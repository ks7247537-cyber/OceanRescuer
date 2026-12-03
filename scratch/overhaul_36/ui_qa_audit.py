import glob, re, os

def audit_ui():
    for sp in sorted(glob.glob('Assets/Scenes/*.unity')):
        if 'Level01' in sp:
            continue
        raw = open(sp, encoding='utf-8').read()
        by_id = {d.splitlines()[0].split('&')[-1].strip(): d for d in raw.split('--- !u!')[1:]}
        print(f'\n==================== UI AUDIT: {os.path.basename(sp)} ====================')
        # Check EventSystem & GraphicRaycaster
        has_es = any('EventSystem' in d or '76c392e42b5098c458856cdf6ecaaaa1' in d for d in by_id.values())
        has_gr = any('dc42784cf147c0c48a680349fa168899' in d for d in by_id.values())
        print(f'  EventSystem={has_es}, GraphicRaycaster={has_gr}')

        # Inspect all Buttons
        for fid, d in by_id.items():
            if 'm_OnClick:' not in d:
                continue
            gid = re.search(r'm_GameObject:\s*\{fileID:\s*(\d+)\}', d).group(1)
            go = by_id[gid]
            name = re.search(r'm_Name:\s*(.*)', go).group(1).strip()
            act = re.search(r'm_IsActive:\s*(\d)', go).group(1)
            inter_m = re.search(r'm_Interactable:\s*(\d)', d)
            inter = inter_m.group(1) if inter_m else '?'
            tg_m = re.search(r'm_TargetGraphic:\s*\{fileID:\s*(\d+)\}', d)
            tg_id = tg_m.group(1) if tg_m else '0'
            ray = '?'
            col_a = '?'
            if tg_id in by_id:
                rm = re.search(r'm_RaycastTarget:\s*(\d)', by_id[tg_id])
                ray = rm.group(1) if rm else '?'
                cm = re.search(r'm_Color:\s*\{[^}]*a:\s*([0-9.]+)\}', by_id[tg_id])
                col_a = cm.group(1) if cm else '?'
            methods = re.findall(r'm_MethodName:\s*(.*)', d)
            targets = re.findall(r'm_Target:\s*\{fileID:\s*(\d+)', d)
            # Get parent GO name
            rt_id = re.search(r'- component:\s*\{fileID:\s*(\d+)\}', go).group(1)
            father_m = re.search(r'm_Father:\s*\{fileID:\s*(\d+)\}', by_id[rt_id])
            parent_name = '?'
            if father_m and father_m.group(1) in by_id:
                pg = re.search(r'm_GameObject:\s*\{fileID:\s*(\d+)\}', by_id[father_m.group(1)])
                if pg and pg.group(1) in by_id:
                    parent_name = re.search(r'm_Name:\s*(.*)', by_id[pg.group(1)]).group(1).strip()
            calls = [(m.strip(), t) for m, t in zip(methods, targets) if m.strip()]
            print(f'  Btn "{parent_name}/{name}" (act={act}, int={inter}, ray={ray}, alpha={col_a}) persistent_calls={calls}')

        # Inspect CanvasScalers
        for fid, d in by_id.items():
            if 'm_ReferenceResolution:' in d:
                mode = re.search(r'm_UiScaleMode:\s*(\d)', d).group(1)
                res = re.search(r'm_ReferenceResolution:\s*(.*)', d).group(1)
                match = re.search(r'm_MatchWidthOrHeight:\s*(.*)', d).group(1)
                print(f'  CanvasScaler: mode={mode}, res={res}, matchW/H={match}')

if __name__ == '__main__':
    audit_ui()
