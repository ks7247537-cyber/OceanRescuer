from PIL import Image

img = Image.open('scratch/exact_neon_circle.png').convert('RGB')
w, h = img.size

# Let's print ASCII of exact_neon_circle.png:
# Pipes are blue/cyan, background is dark blue/water, drawn circle is bright green.
for y in range(0, h, 2):
    row = ""
    for x in range(0, w, 2):
        r, g, b = img.getpixel((x, y))
        # green circle
        if g > 200 and r < 80:
            row += "O"
        # pipe (bright cyan/blue: b > 150, g > 100)
        elif b > 120 and g > 80 and (r < 100):
            row += "#"
        elif r > 100 and g > 50: # fish or orange
            row += "*"
        else:
            row += "."
    print(f"{y:2d}: {row}")
