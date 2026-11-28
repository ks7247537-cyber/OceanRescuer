from PIL import Image
import numpy as np

img = Image.open('Assets/Art/Pipes/t  pipe .png')
arr = np.array(img)
alpha = arr[:, :, 3]
w, h = img.size

# Current pivot in t pipe.png.meta:
# x: 0.4815, y: 0.3952
# PPU = 221
# Scale = 0.97
px = 0.4815 * w # 117.0
py = 0.3952 * h # 49.0 from bottom -> in PIL: 124 - 49 = 75

# Let's find the 3 flanges in t pipe:
# Left flange:
left_ys = np.where(alpha[:, 5] > 100)[0]
unity_left_ys = h - 1 - left_ys
print(f"T pipe Left flange: Y=[{unity_left_ys.min()}..{unity_left_ys.max()}], center Y = {(unity_left_ys.min()+unity_left_ys.max())/2}")

# Right flange:
right_ys = np.where(alpha[:, 238] > 100)[0]
unity_right_ys = h - 1 - right_ys
print(f"T pipe Right flange: Y=[{unity_right_ys.min()}..{unity_right_ys.max()}], center Y = {(unity_right_ys.min()+unity_right_ys.max())/2}")

# Up flange (in Unity top = PIL top = y near 5):
top_xs = np.where(alpha[5, :] > 100)[0]
print(f"T pipe Top flange: X=[{top_xs.min()}..{top_xs.max()}], center X = {(top_xs.min()+top_xs.max())/2}")

print(f"Current Pivot: px = {px:.1f}, py = {py:.1f}")
