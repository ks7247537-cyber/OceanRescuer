import os, re, glob, hashlib, yaml

def load_guid_map():
    gmap = {}
    for mf in glob.glob('Assets/**/*.meta', recursive=True):
        txt = open(mf, encoding='utf-8', errors='ignore').read()
        m = re.search(r'^guid:\s*([0-9a-f]{32})', txt, re.M)
        if m:
            gmap[m.group(1)] = mf[:-5].replace('\\', '/')
    # Also scan package.json/meta for core packages only at top-level or .cs.meta/.asset.meta in Library/PackageCache
    for mf in glob.glob('Library/PackageCache/*/*.meta') + glob.glob('Library/PackageCache/*/**/*.cs.meta', recursive=True) + glob.glob('Library/PackageCache/*/**/*.shader*.meta', recursive=True):
        txt = open(mf, encoding='utf-8', errors='ignore').read()
        m = re.search(r'^guid:\s*([0-9a-f]{32})', txt, re.M)
        if m:
            gmap[m.group(1)] = mf[:-5].replace('\\', '/')
    return gmap

def parse_unity_docs(path):
    raw = open(path, encoding='utf-8', errors='ignore').read()
    # Check PyYAML full parse
    clean = re.sub(r'^--- !u!\d+ &\d+.*$', '---', raw, flags=re.M)
    clean = '\n'.join(l for l in clean.splitlines() if not l.startswith('%'))
    yaml_docs = list(yaml.safe_load_all(clean))

    # Map fileID -> raw block & parsed dict
    parts = raw.split('--- !u!')
    blocks = {}
    for p in parts[1:]:
        hdr = p.splitlines()[0]
        m = re.search(r'&(\d+)', hdr)
        if m:
            blocks[m.group(1)] = '--- !u!' + p
    return yaml_docs, blocks, raw

def audit_scenes_and_prefabs(gmap):
    print('=== 1. SCENE & PREFAB INTEGRITY AUDIT ===')
    build_raw = open('ProjectSettings/EditorBuildSettings.asset', encoding='utf-8').read()
    build_scenes = re.findall(r'path:\s*(Assets/Scenes/[^\s]+)', build_raw)
    print('Build Settings Scenes:', build_scenes)

    for sp in sorted(glob.glob('Assets/Scenes/*.unity')):
        norm = sp.replace('\\', '/')
        in_build = norm in build_scenes
        yaml_docs, blocks, raw = parse_unity_docs(sp)

        # Check internal fileID references (lines without 'guid:')
        dangling_internal = []
        for fid, blk in blocks.items():
            for m in re.finditer(r'\{fileID:\s*(\d+)\}', blk):
                target = m.group(1)
                if target != '0' and target not in blocks:
                    dangling_internal.append((fid, target))

        # Check external GUIDs in Assets + PackageCache
        unknown_guids = set()
        missing_monoscripts = set()
        for m in re.finditer(r'\{fileID:\s*(-?\d+),\s*guid:\s*([0-9a-f]{32}),\s*type:\s*(\d+)\}', raw):
            fid, g, tp = m.groups()
            if g.startswith('0000000000000000'):
                continue
            if g not in gmap:
                # Check if inside any PackageCache .meta (might be prefab/font/material/etc.)
                unknown_guids.add((fid, g, tp))

        print(f'  Scene {norm} | Build={in_build} | Docs={len(yaml_docs)} | DanglingInternal={len(dangling_internal)} | NonAssetsCS_GUIDs={len(unknown_guids)}')
        if dangling_internal:
            print('    [WARN] Dangling internal fileIDs:', dangling_internal[:10])
        if unknown_guids:
            # Resolve remaining from PackageCache any .meta quickly
            rem = []
            for fid, g, tp in sorted(unknown_guids):
                found = False
                for mf in glob.glob('Library/PackageCache/**/*.meta', recursive=True):
                    if g in open(mf, encoding='utf-8', errors='ignore').read():
                        gmap[g] = mf[:-5].replace('\\', '/')
                        found = True
                        break
                if not found:
                    rem.append((fid, g, tp))
            if rem:
                print('    [ERROR] BROKEN EXTERNAL GUIDs:', rem)

    # Check all prefabs
    broken_prefabs = []
    for pf in sorted(glob.glob('Assets/**/*.prefab', recursive=True)):
        raw = open(pf, encoding='utf-8', errors='ignore').read()
        for m in re.finditer(r'\{fileID:\s*(-?\d+),\s*guid:\s*([0-9a-f]{32}),\s*type:\s*(\d+)\}', raw):
            fid, g, tp = m.groups()
            if g.startswith('0000000000000000'): continue
            if g not in gmap:
                found = False
                for mf in glob.glob('Library/PackageCache/**/*.meta', recursive=True):
                    if g in open(mf, encoding='utf-8', errors='ignore').read():
                        gmap[g] = mf[:-5].replace('\\', '/')
                        found = True
                        break
                if not found:
                    broken_prefabs.append((pf.replace('\\', '/'), fid, g, tp))
    print('  Broken Prefab GUIDs:', broken_prefabs if broken_prefabs else 'NONE (all resolved cleanly)')

def audit_scene_manager_bindings(gmap):
    print('\n=== 2. SCENE MANAGER & UI FIELD BINDINGS ===')
    target_scripts = {
        'GameplayHUD.cs', 'GameplayBootstrapper.cs', 'GridManager.cs', 'FlowManager.cs',
        'LevelSelectionManager.cs', 'WorldSelectionManager.cs', 'MainMenuManager.cs',
        'SplashScreenController.cs', 'SplashController.cs', 'ShopManager.cs', 'AudioManager.cs',
        'DeepOceanPressureHUD.cs', 'DeepOceanSonarHUD.cs', 'PowerUpDockUI.cs', 'CreatureAbilityHUD.cs'
    }
    script_guids = {g: os.path.basename(p) for g, p in gmap.items() if os.path.basename(p) in target_scripts or p.endswith('.cs')}
    for sp in sorted(glob.glob('Assets/Scenes/*.unity')):
        _, blocks, _ = parse_unity_docs(sp)
        norm = os.path.basename(sp)
        print(f'  [{norm}]')
        for fid, blk in blocks.items():
            m = re.search(r'm_Script:\s*\{fileID:\s*11500000,\s*guid:\s*([0-9a-f]{32})', blk)
            if not m: continue
            g = m.group(1)
            sname = script_guids.get(g)
            if not sname or 'Script/' not in gmap.get(g, ''):
                continue
            go_m = re.search(r'm_GameObject:\s*\{fileID:\s*(\d+)\}', blk)
            go_name = '?'
            if go_m and go_m.group(1) in blocks:
                nm = re.search(r'm_Name:\s*(.*)', blocks[go_m.group(1)])
                if nm: go_name = nm.group(1).strip()
            # Find serialized fields set to {fileID: 0}
            null_fields = []
            for line in blk.splitlines():
                fm = re.match(r'^  ([a-zA-Z0-9_]+):\s*\{fileID:\s*0\}$', line)
                if fm and fm.group(1) not in ('m_CorrespondingSourceObject', 'm_PrefabInstance', 'm_PrefabAsset', 'm_GameObject'):
                    null_fields.append(fm.group(1))
            print(f'    GO="{go_name}" -> {sname} | null_refs={null_fields if null_fields else "None"}')

def audit_scripts_and_resources():
    print('\n=== 3. RESOURCES & SCENE NAME VALIDATION ===')
    res_files = set()
    for f in glob.glob('Assets/Resources/**/*', recursive=True):
        if os.path.isfile(f) and not f.endswith('.meta'):
            rel = f.replace('\\', '/').split('Assets/Resources/', 1)[1]
            res_files.add(os.path.splitext(rel)[0])

    build_raw = open('ProjectSettings/EditorBuildSettings.asset', encoding='utf-8').read()
    build_scene_names = {os.path.splitext(os.path.basename(p))[0] for p in re.findall(r'path:\s*(Assets/Scenes/[^\s]+)', build_raw)}

    # Check Resources.Load & SceneLoader calls
    missing_res = []
    missing_prefabs = []
    bad_scenes = []
    for cs in sorted(glob.glob('Assets/Script/**/*.cs', recursive=True)):
        txt = open(cs, encoding='utf-8', errors='ignore').read()
        for m in re.finditer(r'Resources\.Load(?:<[^>]+>)?\("([^"]+)"\)', txt):
            p = m.group(1)
            if p not in res_files:
                missing_res.append((cs.replace('\\', '/'), p))
        for m in re.finditer(r'LoadPrefab\("([^"]+)"\)', txt):
            p = 'Prefabs/' + m.group(1)
            if p not in res_files:
                missing_prefabs.append((cs.replace('\\', '/'), m.group(1)))
        for m in re.finditer(r'(?:SceneLoader\.LoadScene|SceneManager\.LoadScene)\("([^"]+)"', txt):
            sc = m.group(1)
            if sc not in build_scene_names:
                bad_scenes.append((cs.replace('\\', '/'), sc))
    print('  Missing Resources.Load literal paths:', missing_res if missing_res else 'NONE')
    print('  LoadPrefab paths not in Resources/Prefabs (uses programmatic/fallback):', missing_prefabs)
    print('  Invalid LoadScene names:', bad_scenes if bad_scenes else 'NONE')

def audit_36_levels_runtime_integrity():
    print('\n=== 4. 36-LEVEL RUNTIME LOADING & WORLD ISOLATION AUDIT ===')
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from final_disk_audit import parse_unity_level_yaml
    worlds = [(0, 'CoralReef', 'Coral Reef'), (1, 'DeepOcean', 'Deep Ocean'), (2, 'LostCity', 'Lost City')]
    errors = []
    for w_idx, folder, w_name in worlds:
        for l in range(1, 13):
            p = f'Assets/Resources/Levels/{folder}/Level_{l:02d}.asset'
            if not os.path.exists(p):
                errors.append(f'Missing {p}')
                continue
            cfg = parse_unity_level_yaml(p)
            # Check worldName matches
            if cfg.get('worldName') != w_name:
                errors.append(f'{p}: worldName={cfg.get("worldName")} != {w_name}')
            if cfg.get('levelNumber') != l:
                errors.append(f'{p}: levelNumber={cfg.get("levelNumber")} != {l}')
            # Check Coral Reef root mirror
            if w_idx == 0:
                mp = f'Assets/Resources/Levels/Level_{l:02d}.asset'
                if not os.path.exists(mp) or open(p, 'rb').read() != open(mp, 'rb').read():
                    errors.append(f'Mirror mismatch {p} vs {mp}')
            # Check bounds of sourceCell, sinkCell, valves, gates, boosters, etc.
            src, snk = cfg['sourceCell'], cfg['sinkCell']
            pts = cfg['pipeTypes']
            for nm, cell in [('source', src), ('sink', snk)]:
                if not (0 <= cell[0] < 9 and 0 <= cell[1] < 5) or pts[cell[1]*9 + cell[0]] < 0:
                    errors.append(f'{p}: {nm} {cell} empty or out of bounds')
            for v in cfg.get('valves', []):
                gp = v['gridPos']
                if pts[gp[1]*9 + gp[0]] < 0:
                    errors.append(f'{p}: valve@{gp} on empty tile')
            for g in cfg.get('gates', []):
                gp = g['gridPos']
                if pts[gp[1]*9 + gp[0]] < 0:
                    errors.append(f'{p}: gate@{gp} on empty tile')
                # World isolation checks
                gt = g['gateType']
                if gt == 'PressureLockGate' and w_idx != 1:
                    errors.append(f'{p}: PressureLockGate leaked into World {w_idx}')
                if gt in ('TempleDoor', 'StoneBridge') and w_idx != 2:
                    errors.append(f'{p}: {gt} leaked into World {w_idx}')
            # Check WorldConfig isolation
            if w_idx != 1:
                for key in ('boosters', 'oxygenLeaks', 'tremors', 'diversions', 'beacons'):
                    if cfg.get(key):
                        errors.append(f'{p}: DeepOcean feature {key} leaked into World {w_idx}')
                if cfg.get('abyssalDarkness', 0) > 0:
                    errors.append(f'{p}: abyssalDarkness leaked into World {w_idx}')
            if w_idx != 2:
                for key in ('ancientRunes', 'energyRelics', 'ancientSeals'):
                    if cfg.get(key):
                        errors.append(f'{p}: LostCity feature {key} leaked into World {w_idx}')
            # Check World 2 Seals link to an actual TempleDoor
            door_pos = {g['gridPos'] for g in cfg.get('gates', []) if g['gateType'] == 'TempleDoor'}
            for sl in cfg.get('ancientSeals', []):
                if sl.get('linkedDoorPos') not in door_pos:
                    errors.append(f'{p}: AncientSeal linkedDoorPos={sl.get("linkedDoorPos")} missing TempleDoor')

    print('  36-Level Runtime & Isolation Errors:', errors if errors else 'NONE (All 36 assets verified clean!)')

    # Check WorldConfig assets
    print('\n=== 5. WORLD CONFIG ASSETS CHECK ===')
    for wf in sorted(glob.glob('Assets/Resources/Worlds/*.asset')):
        txt = open(wf, encoding='utf-8').read()
        wi = re.search(r'worldIndex:\s*(\d+)', txt).group(1)
        dn = re.search(r'displayName:\s*(.*)', txt).group(1)
        lp = re.search(r'levelResourcePath:\s*(.*)', txt).group(1)
        bg = re.search(r'backgroundSprite:\s*(.*)', txt).group(1)
        print(f'  {wf.replace(chr(92), "/")} | worldIndex={wi} | name={dn} | path={lp} | bg={bg}')

if __name__ == '__main__':
    gmap = load_guid_map()
    audit_scenes_and_prefabs(gmap)
    audit_scene_manager_bindings(gmap)
    audit_scripts_and_resources()
    audit_36_levels_runtime_integrity()
