import os, re

def inspect_scene_ui(path):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()
    docs = text.split("--- !u!")
    gos = {}
    rtrans = {}
    monos = []
    cgroups = {}
    images = {}
    for d in docs[1:]:
        hdr = d.splitlines()[0]
        m = re.match(r"(\d+) &(\d+)", hdr)
        if not m:
            continue
        tid, fid = m.group(1), m.group(2)
        if tid == "1":
            nm = re.search(r"m_Name: (.*)", d)
            ac = re.search(r"m_IsActive: (\d+)", d)
            gos[fid] = {"name": nm.group(1).strip() if nm else "", "active": ac.group(1) if ac else "1"}
        elif tid == "224":
            go = re.search(r"m_GameObject: \{fileID: (\d+)\}", d)
            pa = re.search(r"m_Father: \{fileID: (\d+)\}", d)
            amin = re.search(r"m_AnchorMin: \{x: ([^,]+), y: ([^}]+)\}", d)
            amax = re.search(r"m_AnchorMax: \{x: ([^,]+), y: ([^}]+)\}", d)
            apos = re.search(r"m_AnchoredPosition: \{x: ([^,]+), y: ([^}]+)\}", d)
            sdel = re.search(r"m_SizeDelta: \{x: ([^,]+), y: ([^}]+)\}", d)
            if go:
                rtrans[fid] = {
                    "go": go.group(1),
                    "father": pa.group(1) if pa else "0",
                    "amin": amin.groups() if amin else None,
                    "amax": amax.groups() if amax else None,
                    "apos": apos.groups() if apos else None,
                    "sdel": sdel.groups() if sdel else None,
                }
        elif tid == "225":
            go = re.search(r"m_GameObject: \{fileID: (\d+)\}", d)
            al = re.search(r"m_Alpha: ([^\n]+)", d)
            intc = re.search(r"m_Interactable: (\d+)", d)
            br = re.search(r"m_BlocksRaycasts: (\d+)", d)
            if go:
                cgroups[go.group(1)] = (al.group(1) if al else "?", intc.group(1) if intc else "?", br.group(1) if br else "?")
        elif tid == "114":
            monos.append((fid, d))
            if "m_RaycastTarget:" in d:
                go = re.search(r"m_GameObject: \{fileID: (\d+)\}", d)
                rt = re.search(r"m_RaycastTarget: (\d+)", d)
                if go and rt:
                    images[fid] = (go.group(1), rt.group(1))

    go_to_rt = {v["go"]: k for k, v in rtrans.items()}
    rt_to_go = {k: v["go"] for k, v in rtrans.items()}

    def get_path(goid):
        parts = []
        cur = goid
        seen = set()
        while cur and cur != "0" and cur not in seen:
            seen.add(cur)
            parts.append(gos.get(cur, {}).get("name", "?"))
            rt = go_to_rt.get(cur)
            if not rt:
                break
            f_rt = rtrans[rt]["father"]
            cur = rt_to_go.get(f_rt, "0")
        return "/".join(reversed(parts))

    print(f"\n=== {os.path.basename(path)} ===")
    for fid, d in monos:
        if "m_OnClick:" in d:
            go = re.search(r"m_GameObject: \{fileID: (\d+)\}", d)
            goid = go.group(1) if go else "?"
            tg = re.search(r"m_TargetGraphic: \{fileID: (\d+)\}", d)
            tg_id = tg.group(1) if tg else "?"
            inter = re.search(r"m_Interactable: (\d+)", d)
            methods = re.findall(r"m_Target: \{fileID: (\d+)[^\n]*\n\s*m_MethodName: ([^\n]*)", d)
            p = get_path(goid)
            img_info = images.get(tg_id, None)
            if methods or "WorldCard" in p:
                print(f"  BTN {p} (btnFid={fid}, go={goid}, active={gos.get(goid,{}).get('active')}, inter={inter.group(1) if inter else '?'}, tg={tg_id}, tgImg={img_info}): persistent={methods}")
        for slot in [
            "backButton", "soundOnButton", "soundOffButton", "musicOnButton", "musicOffButton",
            "soundButton", "musicButton", "closeButton", "tabItems", "tabEnergy", "tabRewards",
            "tabGems", "pauseSettingsBtn", "settingsPanel", "pausePanel", "shopPanel",
            "winPanel", "failPanel", "rewardPanel", "insufficientEnergyDialog",
            "playButton", "shopButton", "settingsButton", "retryBtn", "replayBtnWin",
            "menuBtn", "mainMenuBtnWin", "pauseButton", "nextLevelBtn", "undoButton",
            "restartButton", "resumeButton", "pauseRestartBtn", "pauseMenuBtn",
            "rewardCollectButton"
        ]:
            m = re.search(rf"^\s+{slot}: \{{fileID: (\d+)", d, re.M)
            if m:
                go = re.search(r"m_GameObject: \{fileID: (\d+)\}", d)
                p = get_path(go.group(1)) if go else "?"
                print(f"  SLOT [{p} mono={fid}] {slot} -> {m.group(1)}")
        if "worldCards:" in d:
            go = re.search(r"m_GameObject: \{fileID: (\d+)\}", d)
            p = get_path(go.group(1)) if go else "?"
            wc_block = re.search(r"worldCards:(.*?)(?:\n  [a-zA-Z_]+:|\Z)", d, re.S)
            print(f"  SLOT [{p}] worldCards: {wc_block.group(1).strip() if wc_block else '?'}")

    for goid, cg in cgroups.items():
        print(f"  CanvasGroup {get_path(goid)} (active={gos.get(goid,{}).get('active')}): alpha={cg[0]}, interactable={cg[1]}, blocksRaycasts={cg[2]}")

for sc in ["SplashScene.unity", "MainMenuScene.unity", "WorldSelectionScene.unity", "LevelSelectionScene.unity", "GameplayScene.unity"]:
    inspect_scene_ui(os.path.join("Assets/Scenes", sc))
