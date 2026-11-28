from PIL import Image, ImageDraw

img = Image.open('Assets/Art/Pipes/curved pipe.png').convert('RGBA')
draw = ImageDraw.Draw(img)

# Draw pivot: px=107.5, py_pil = (1-0.6754)*171 = 55.5
px = 0.6891 * 156
py_pil = (1.0 - 0.6754) * 171

draw.ellipse((px-5, py_pil-5, px+5, py_pil+5), fill=(255, 0, 0, 255))
img.save('scratch/elbow_pivot.png')
print(f"Pivot at: ({px:.1f}, {py_pil:.1f}) in 156x171 image")
