import os, sys
from collections import deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from final_disk_audit import parse_unity_level_yaml
from exact_solver import (
    DIRS, OPP, has_op, rot_cost, solve_global_min_moves,
    simulate_flow_exact, compute_deep_ocean_psi, is_adjacent
)

def shortest_pipe_bfs_ignoring_gates(cfg, w=9, h=5):
    """Shortest path on active pipe grid using rotations alone (ignoring valves/gates/runes)."""
    src = cfg['sourceCell']
    snk = cfg['sinkCell']
    pts = cfg['pipeTypes']
    q = deque([[src]])
    seen = {src}
    while q:
        path = q.popleft()
        cur = path[-1]
        if cur == snk:
            return len(path)
        for d, (dx, dy) in enumerate(DIRS):
            nx, ny = cur[0] + dx, cur[1] + dy
            nxt = (nx, ny)
            if 0 <= nx < w and 0 <= ny < h and nxt not in seen:
                idx = ny * w + nx
                if pts[idx] >= 0:
                    seen.add(nxt)
                    q.append(path + [nxt])
    return 999

def check_bypass_without_ability(cfg):
    cfg_no = dict(cfg)
    cfg_no['abilityUses'] = 0
    mv, sol = solve_global_min_moves(cfg_no)
    return mv if sol is not None else 999

def check_bypass_ignoring_diversion(cfg):
    if not cfg.get('diversions'):
        return None
    cfg_nd = dict(cfg)
    cfg_nd['diversions'] = []
    mv, sol = solve_global_min_moves(cfg_nd)
    return mv if sol is not None else 999

def compute_leak_psi_check(cfg, rots, onoffs, dirs, cleared, lvl_idx):
    pl_gates = [g for g in cfg.get('gates', []) if g['gateType'] == 'PressureLockGate']
    leaks = cfg.get('oxygenLeaks', [])
    if not pl_gates:
        return None
    sim_pre = simulate_flow_exact(cfg, rots, onoffs, dirs, cleared, opened_pl_gates=set())
    vis_pre = sim_pre['visited']
    repaired_all = {l['gridPos'] for l in leaks if l['gridPos'] in vis_pre}
    psi_rep_nv = compute_deep_ocean_psi(cfg, rots, vis_pre, lvl_idx, vented_valves=0, repaired_leaks=repaired_all)
    psi_rep_v = compute_deep_ocean_psi(cfg, rots, vis_pre, lvl_idx, vented_valves=1, repaired_leaks=repaired_all)
    psi_unrep_v = compute_deep_ocean_psi(cfg, rots, vis_pre, lvl_idx, vented_valves=0, repaired_leaks=set())
    return psi_rep_nv, psi_rep_v, psi_unrep_v, (pl_gates[0]['minPressure'], pl_gates[0]['maxPressure'])

def run_stress_audit():
    records = []
    for w_idx, (folder, wname) in enumerate([('CoralReef', 'Coral Reef'), ('DeepOcean', 'Deep Ocean'), ('LostCity', 'Lost City')]):
        print(f'\n==================== STRESS AUDIT: {wname} ====================')
        for lvl in range(1, 13):
            path = f'Assets/Resources/Levels/{folder}/Level_{lvl:02d}.asset'
            cfg = parse_unity_level_yaml(path)
            gmin, sol = solve_global_min_moves(cfg)
            cost, plist, rots, onoffs, dirs, clr, sim = sol
            pts = cfg['pipeTypes']
            inits = cfg['initialRotations']
            dir_v_pos = {v['gridPos'] for v in cfg['valves'] if v['valveType'] == 'Directional'}
            onoff_closed = {v['gridPos'] for v in cfg['valves'] if v['valveType'] == 'OnOff' and not v['isInitiallyOpen']}

            # Pre-aligned playable tiles (excluding src, snk, dir valves, and Cross pt==3)
            pre_aln_rotatable = 0
            rotatable_vis = 0
            for p in sim['visited']:
                if p == cfg['sourceCell'] or p == cfg['sinkCell'] or p in dir_v_pos:
                    continue
                idx = p[1] * 9 + p[0]
                pt = pts[idx]
                if pt == 3:
                    continue
                rotatable_vis += 1
                if rot_cost(pt, inits[idx], rots[idx]) == 0:
                    pre_aln_rotatable += 1

            # Creature ability bypass check
            no_ab_min = check_bypass_without_ability(cfg) if cfg.get('abilityUses', 0) > 0 else 999
            ability_bypassable = (cfg.get('abilityUses', 0) > 0 and no_ab_min <= cfg['maxMoves'])

            # Diversion relevance check
            nd_min = check_bypass_ignoring_diversion(cfg)
            div_helps = (nd_min is not None and nd_min < gmin)

            # Shortest grid path ignoring gates
            geo_min_len = shortest_pipe_bfs_ignoring_gates(cfg)
            path_ratio = len(plist) - geo_min_len

            # Valves check
            dir_bypass = [vp for vp in dir_v_pos if vp not in sim['visited'] or (dirs[vp] - next(v['allowedDirection'] for v in cfg['valves'] if v['gridPos']==vp) + 4)%4 == 0]
            onoff_bypass = [vp for vp in onoff_closed if vp not in onoffs]

            # Unused pipes & active decoy vs disconnected stub
            total_pipes = sum(1 for x in pts if x >= 0)
            unused = total_pipes - len(sim['visited'])
            # Count how many unused cells are adjacent to ANY visited cell (live deceptive branches) vs isolated behind other unused cells
            vis_set = set(sim['visited'])
            unused_cells = {(i % 9, i // 9) for i, x in enumerate(pts) if x >= 0} - vis_set
            # BFS from vis_set through unused_cells
            connected_decoys = set()
            dq = deque([p for p in unused_cells if any(is_adjacent(p, vp) for vp in vis_set)])
            while dq:
                c = dq.popleft()
                if c in connected_decoys:
                    continue
                connected_decoys.add(c)
                for n in unused_cells:
                    if n not in connected_decoys and is_adjacent(c, n):
                        dq.append(n)
            isolated_decoys = len(unused_cells) - len(connected_decoys)

            # Turns
            turns = 0
            for i in range(1, len(plist) - 1):
                dx1, dy1 = plist[i][0] - plist[i-1][0], plist[i][1] - plist[i-1][1]
                dx2, dy2 = plist[i+1][0] - plist[i][0], plist[i+1][1] - plist[i][1]
                if (dx1, dy1) != (dx2, dy2):
                    turns += 1

            # Margin & Relic
            raw_margin = cfg['maxMoves'] - gmin
            eff_margin = raw_margin + sim.get('bonus_moves', 0)

            # Leak/Pressure check
            pl_info = compute_leak_psi_check(cfg, rots, onoffs, dirs, clr, lvl - 1) if w_idx == 1 else None

            # Flags
            flags = []
            if ability_bypassable:
                flags.append(f'ABILITY_BYPASSABLE(min_no_ab={no_ab_min}<={cfg["maxMoves"]})')
            if dir_bypass:
                flags.append(f'DIR_VALVE_ISSUE({dir_bypass})')
            if onoff_bypass:
                flags.append(f'ONOFF_BYPASSED({onoff_bypass})')
            if unused < 3:
                flags.append(f'LOW_DECOY({unused})')
            if isolated_decoys > 0:
                flags.append(f'ISOLATED_DECOY({isolated_decoys})')
            if rotatable_vis > 0 and pre_aln_rotatable >= 4:
                flags.append(f'HIGH_PREALN({pre_aln_rotatable}/{rotatable_vis})')
            if path_ratio == 0 and w_idx >= 1:
                flags.append(f'SHORTEST_GEO_PATH(len={len(plist)}==bfs)')
            if div_helps:
                flags.append(f'DIV_MATTERS(min_no_div={nd_min}<{gmin})')
            elif cfg.get('diversions'):
                flags.append(f'DIV_DECORATIVE(no_div_min={nd_min})')
            if eff_margin >= 4:
                flags.append(f'HIGH_EFF_MARGIN(+{eff_margin})')
            if pl_info:
                nv, v_rep, v_unrep, (pmin, pmax) = pl_info
                if pmin <= v_unrep <= pmax:
                    flags.append(f'LEAK_IGNORABLE(unrep={v_unrep:.1f})')
                flags.append(f'PSI[nv={nv:.1f},v={v_rep:.1f},unrep={v_unrep:.1f},win={pmin}-{pmax}]')

            active_mask = frozenset((i % 9, i // 9) for i, x in enumerate(pts) if x >= 0)
            records.append((f'{folder} L{lvl:02d}', cfg['levelName'], w_idx, lvl, gmin, cfg['maxMoves'], raw_margin, eff_margin, turns, unused, pre_aln_rotatable, rotatable_vis, path_ratio, active_mask, tuple(plist), flags))
            print(
                f'L{lvl:02d} {cfg["levelName"]:21s} | Min={gmin:2d} Max={cfg["maxMoves"]:2d} (+{raw_margin}/eff+{eff_margin}) '
                f'| GeoGap=+{path_ratio:2d} Turns={turns:2d} Decoy={unused:2d} PreAln={pre_aln_rotatable:2d}/{rotatable_vis:2d} '
                f'| {" ; ".join(flags) if flags else "CLEAN"}'
            )

    print('\n==================== TOPOLOGY & GRID OVERLAP (>0.68 Jaccard) ====================')
    for i in range(len(records)):
        for j in range(i + 1, len(records)):
            m1, m2 = records[i][13], records[j][13]
            jacc = len(m1 & m2) / len(m1 | m2)
            p1, p2 = set(records[i][14]), set(records[j][14])
            pjacc = len(p1 & p2) / len(p1 | p2)
            if jacc >= 0.68 or pjacc >= 0.72:
                print(f'  SIMILAR: {records[i][0]} vs {records[j][0]} | MaskJacc={jacc:.2f}, MainPathJacc={pjacc:.2f}')

if __name__ == '__main__':
    run_stress_audit()
