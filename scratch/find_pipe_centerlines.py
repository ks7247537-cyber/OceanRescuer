from PIL import Image
import numpy as np

img = Image.open('Assets/Art/Pipes/curved pipe.png')
arr = np.array(img)
alpha = arr[:, :, 3]

# Bottom flange is horizontal across X:
# Where is its horizontal center?
bottom_xs = np.where(alpha[168, :] > 100)[0]
center_x = (bottom_xs.min() + bottom_xs.max()) / 2.0
print(f"Bottom flange X range: [{bottom_xs.min()}..{bottom_xs.max()}], Center X = {center_x:.1f}")

# Left flange is vertical across Y (in PIL):
left_ys = np.where(alpha[:, 8] > 100)[0]
# In Unity Y: (171 - 1 - y)
unity_ys = 170 - left_ys
center_y_unity = (unity_ys.min() + unity_ys.max()) / 2.0
print(f"Left flange Unity Y range: [{unity_ys.min()}..{unity_ys.max()}], Center Y = {center_y_unity:.1f}")

# Current pivot in curved pipe.png.meta:
# x = 0.6891 * 156 = 107.5
# y = 0.6754 * 171 = 115.5
print(f"Current Unity Pivot: px = {0.6891 * 156:.1f}, py = {0.6754 * 171:.1f}")
