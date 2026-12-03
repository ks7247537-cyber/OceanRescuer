import os, sys, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from final_disk_audit import parse_unity_level_yaml
from exact_solver import solve_global_min_moves, has_op, DIRS, rot_cost

def audit_all():
    route_shapes = {}
    for folder, wname in [('CoralReef', 'Coral Reef'), ('DeepOcean', 'Deep Ocean'), ('LostCity', 'Lost City')]:
        print(f'\n=== {wname} Structural & Anti-Repetition Audit ===')
        for lvl in range(1, 13):
            cfg = parse_unity_level_yaml(f'Assets/Resources/Levels/{folder}/Level_{lvl:02d}.asset')
            gmin, sol = solve_global_min_moves(cfg)
            cost, plist, rots, onoffs, dirs, clr, sim = sol
            pts = cfg['pipeTypes']
            s_cnt = sum(1 for x in pts if x == 0)
            e_cnt = sum(1 for x in pts if x == 1)
            t_cnt = sum(1 for x in pts if x == 2)
            x_cnt = sum(1 for x in pts if x == 3)
            total = s_cnt + e_cnt + t_cnt + x_cnt
            unused = total - len(sim['visited'])
            turns = 0
            for i in range(1, len(plist)-1):
                dx1, dy1 = plist[i][0]-plist[i-1][0], plist[i][1]-plist[i-1][1]
                dx2, dy2 = plist[i+1][0]-plist[i][0], plist[i+1][1]-plist[i][1]
                if (dx1, dy1) != (dx2, dy2): turns += 1
            pre_aligned = 0
            dir_v_pos = {v['gridPos'] for v in cfg['valves'] if v['valveType'] == 'Directional'}
            for p in sim['visited']:
                if p == cfg['sourceCell'] or p == cfg['sinkCell'] or p in dir_v_pos: continue
                idx = p[1]*9 + p[0]
                pt = pts[idx]
                if rot_cost(pt, cfg['initialRotations'][idx], rots[idx]) == 0:
                    pre_aligned += 1
            # Count how many decoy tiles have active gate/valve/bait
            shape_sig = tuple(plist)
            dup = route_shapes.get(shape_sig)
            route_shapes[shape_sig] = f'{folder} L{lvl:02d}'
            onoff_cnt = sum(1 for v in cfg['valves'] if v['valveType'] == 'OnOff')
            dir_cnt = len(dir_v_pos)
            gate_cnt = len(cfg['gates'])
            print(
                f'L{lvl:02d} {cfg["levelName"]:22s} | Min={gmin:2d} Max={cfg["maxMoves"]:2d} | '
                f'P={total:2d}(S{s_cnt:2d},E{e_cnt:2d},T{t_cnt:2d},X{x_cnt}) | Path={len(plist):2d} Vis={len(sim["visited"]):2d} '
                f'Decoy={unused:2d} Turns={turns:2d} PreAln={pre_aligned} | V(O{onoff_cnt},D{dir_cnt}) G={gate_cnt} | Dup={dup}'
            )

if __name__ == '__main__':
    audit_all()
