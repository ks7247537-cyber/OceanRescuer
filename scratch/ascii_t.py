from PIL import Image

img = Image.open('Assets/Art/Pipes/t  pipe .png').convert('RGBA')
img_small = img.resize((40, 20))
for y in range(20):
    row = ""
    for x in range(40):
        r, g, b, a = img_small.getpixel((x, y))
        row += "#" if a > 50 else " "
    print(row)
