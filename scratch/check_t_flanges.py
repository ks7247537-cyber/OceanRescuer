from PIL import Image
import numpy as np

img = Image.open('Assets/Art/Pipes/t  pipe .png')
arr = np.array(img)
alpha = arr[:, :, 3]
w, h = img.size

# PPU = 221. Scale = 0.97. Pivot = (0.4815, 0.3952)
# px = 0.4815 * 243 = 117.0 px
# py = 0.3952 * 124 = 49.0 px from bottom (in PIL: 124 - 49 = 75 px from top)

px = 0.4815 * w
py = 0.3952 * h
ppu = 221.0
scale = 0.97

# T has 3 openings: Left, Right, Up (or Down?)
# Let's check non-zero alpha at Left (x=0..15), Right (x=230..242), Top (y=0..15 in PIL), Bottom (y=110..123 in PIL)
print("T pipe alpha checks:")
print("Left (x=5): max alpha =", alpha[:, 5].max())
print("Right (x=238): max alpha =", alpha[:, 238].max())
print("Top in PIL (y=5): max alpha =", alpha[5, :].max())
print("Bottom in PIL (y=118): max alpha =", alpha[118, :].max())
