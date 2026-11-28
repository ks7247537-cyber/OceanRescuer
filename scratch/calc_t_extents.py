from PIL import Image
import numpy as np

img = Image.open('Assets/Art/Pipes/t  pipe .png')
arr = np.array(img)
alpha = arr[:, :, 3]
w, h = img.size

px = 0.4815 * w # 117.0
py = 0.3952 * h # 49.0 from bottom -> 124 - 49 = 75 in PIL
ppu = 221.0
scale = 0.97

# Left opening flange (x near 5):
# Right opening flange (x near 238):
# Up opening flange in Unity (y near top in Unity = y near 0..5 in PIL):
# Distance to Left:
d_left = (px - 5) / ppu * scale
d_right = (238 - px) / ppu * scale
d_up = (h - 5 - py) / ppu * scale # in Unity Y: 124 - 5 = 119. 119 - 49 = 70 px.

print(f"T pipe extents:")
print(f"  Left:  {d_left:.3f} units")
print(f"  Right: {d_right:.3f} units")
print(f"  Up:    {d_up:.3f} units")
