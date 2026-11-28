from PIL import Image
import numpy as np

img = Image.open('Assets/Art/Pipes/curved pipe.png')
print("Image size:", img.size)

# Let's inspect where the pipe openings are in curved pipe.png!
# In Unity sprite texture: y=0 is bottom in Unity, but in PIL y=0 is top.
arr = np.array(img)
alpha = arr[:, :, 3]

# Check edges: Top, Bottom, Left, Right
print("Alpha along Left edge (x=4):", alpha[:, 4].max())
print("Alpha along Right edge (x=150):", alpha[:, 150].max())
print("Alpha along Top edge (y=4):", alpha[4, :].max())
print("Alpha along Bottom edge (y=166):", alpha[166, :].max())
