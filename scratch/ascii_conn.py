from PIL import Image

for name, path in [("conn_73", "scratch/conn_73_crop.png"), ("conn_85", "scratch/conn_85_crop.png")]:
    img = Image.open(path).convert('RGBA')
    w, h = img.size
    print(f"\n=== {name} ===")
    for y in range(0, h, 2):
        row = ""
        for x in range(0, w, 2):
            r, g, b, a = img.getpixel((x, y))
            # Background is (0, 40, 80)
            if (r == 0 and g == 40 and b == 80) or a < 50:
                row += " "
            else:
                row += "#"
        print(f"{y:2d}: {row}")
