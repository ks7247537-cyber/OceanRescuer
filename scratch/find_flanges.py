from PIL import Image
import numpy as np

img = Image.open('Assets/Art/Pipes/curved pipe.png')
w, h = img.size
arr = np.array(img)
alpha = arr[:, :, 3]

# In Unity, pivot is (0.6891, 0.6754)
# That is: px = 0.6891 * 156 = 107.5 px from left
# py = 0.6754 * 171 = 115.5 px from bottom (which is 171 - 115.5 = 55.5 px from top in PIL)
# PPU = 155. Scale = 0.73.

# In curved pipe.png:
# Where are the two flanges?
# Let's find rows and columns with high alpha:
print("curved pipe:")
print("Top-most row with alpha > 100:", np.where(alpha > 100)[0].min())
print("Bottom-most row with alpha > 100:", np.where(alpha > 100)[0].max())
print("Left-most col with alpha > 100:", np.where(alpha > 100)[1].min())
print("Right-most col with alpha > 100:", np.where(alpha > 100)[1].max())

# In straight pipe.png:
img_s = Image.open('Assets/Art/Pipes/straight pipe.png')
ws, hs = img_s.size
arr_s = np.array(img_s)
alpha_s = arr_s[:, :, 3]
print("\nstraight pipe:")
print("Left-most col with alpha > 100:", np.where(alpha_s > 100)[1].min(), "of", ws)
print("Right-most col with alpha > 100:", np.where(alpha_s > 100)[1].max(), "of", ws)
