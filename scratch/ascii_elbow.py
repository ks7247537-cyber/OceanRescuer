from PIL import Image

# Let's save a clear ASCII representation of curved pipe
img = Image.open('Assets/Art/Pipes/curved pipe.png').convert('RGBA')
img_small = img.resize((30, 30))
for y in range(30):
    row = ""
    for x in range(30):
        r, g, b, a = img_small.getpixel((x, y))
        row += "#" if a > 50 else " "
    print(row)
