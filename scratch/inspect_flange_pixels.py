from PIL import Image
import numpy as np

# Load curved pipe
img_elbow = Image.open('Assets/Art/Pipes/curved pipe.png').convert('RGBA')
w, h = img_elbow.size

# Let's inspect the actual alpha and RGB of curved pipe around the flanges:
# Bottom flange: y in PIL near 170.
# Left flange: x in PIL near 0..15.
# Let's see what the pixels look like at the flange edges:
arr = np.array(img_elbow)

print("Bottom flange rows (PIL y=155..170):")
for y in range(155, 171):
    alpha_row = arr[y, :, 3]
    non_zero = np.where(alpha_row > 10)[0]
    if len(non_zero) > 0:
        print(f"  PIL y={y} (Unity Y={170-y}): X=[{non_zero.min()}..{non_zero.max()}], max alpha={alpha_row.max()}")

print("\nLeft flange cols (PIL x=0..15):")
for x in range(0, 16):
    alpha_col = arr[:, x, 3]
    non_zero = np.where(alpha_col > 10)[0]
    if len(non_zero) > 0:
        print(f"  PIL x={x}: Y=[{non_zero.min()}..{non_zero.max()}], max alpha={alpha_col.max()}")
