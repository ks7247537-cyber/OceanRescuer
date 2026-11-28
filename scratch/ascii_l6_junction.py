from PIL import Image

for sc in [73, 85, 86, 100]:
    img = Image.open(f'scratch/crop_l6_{sc}.png').convert('RGBA')
    w, h = img.size
    print(f"\n=== Scale {sc}% ===")
    # Check vertical seam along the pipe at x = 125 (Col 3 center)
    # y = 140..170 is the junction between Row 1 and Row 2
    for y in range(140, 170, 2):
        row = ""
        for x in range(100, 160, 2):
            r, g, b, a = img.getpixel((x, y))
            if (r == 20 and g == 50 and b == 90) or a < 50:
                row += " "
            else:
                row += "#"
        print(f"y={y:3d}: {row}")
