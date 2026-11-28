import os
import re
from puzzle_designer import solve_bfs, calc_min_moves
from generate_and_apply_levels import LEVELS_CONFIG, update_yaml_field, update_yaml_vector2, update_yaml_int_list

def apply_levels():
    updated_files = []
    
    # Also handle LostCity L01 targetMovesFor3Stars fix:
    lc_l01_path = "Assets/Resources/Levels/LostCity/Level_01.asset"
    if os.path.exists(lc_l01_path):
        with open(lc_l01_path, 'r', encoding='utf-8') as f:
            c = f.read()
        c = update_yaml_field(c, "targetMovesFor3Stars", "22")
        c = update_yaml_field(c, "maxMoves", "30")
        with open(lc_l01_path, 'w', encoding='utf-8') as f:
            f.write(c)
        updated_files.append(lc_l01_path)

    for (world, lvl_num), cfg in LEVELS_CONFIG.items():
        # Find all target files
        targets = []
        if world == "CoralReef":
            targets.append(f"Assets/Resources/Levels/CoralReef/Level_{lvl_num:02d}.asset")
            targets.append(f"Assets/Resources/Levels/Level_{lvl_num:02d}.asset")
        elif world == "DeepOcean":
            targets.append(f"Assets/Resources/Levels/DeepOcean/Level_{lvl_num:02d}.asset")
        elif world == "LostCity":
            targets.append(f"Assets/Resources/Levels/LostCity/Level_{lvl_num:02d}.asset")
            
        for path in targets:
            if not os.path.exists(path):
                print(f"Warning: {path} not found")
                continue
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            content = update_yaml_vector2(content, "sourceCell", cfg["src"][0], cfg["src"][1])
            content = update_yaml_vector2(content, "sinkCell", cfg["snk"][0], cfg["snk"][1])
            content = update_yaml_field(content, "targetMovesFor3Stars", str(cfg["3*"]))
            content = update_yaml_field(content, "maxMoves", str(cfg["max"]))
            
            content = update_yaml_int_list(content, "pipeTypes", cfg["pts"])
            content = update_yaml_int_list(content, "initialRotations", cfg["irots"])
            content = update_yaml_int_list(content, "solutionRotations", cfg["srots"])
            
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
            updated_files.append(path)
            
    print(f"Successfully updated {len(updated_files)} level files.")

if __name__ == "__main__":
    apply_levels()
