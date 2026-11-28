from PIL import Image
import numpy as np

s_img = Image.open('Assets/Art/Pipes/straight pipe.png')
e_img = Image.open('Assets/Art/Pipes/curved pipe.png')

# In straight pipe, what is the outer pipe body thickness (excluding flange collar)?
# Let's inspect column 123 (center):
s_arr = np.array(s_img)
s_alpha = s_arr[:, 123, 3]
s_ys = np.where(s_alpha > 50)[0]
s_thickness_px = s_ys.max() - s_ys.min() + 1
s_thickness_units = s_thickness_px / 225.0 * 1.0
print(f"Straight pipe body thickness: {s_thickness_px} px = {s_thickness_units:.3f} world units")

# In curved pipe, what is the pipe thickness at the bottom opening (y=160)?
e_arr = np.array(e_img)
e_alpha = e_arr[160, :, 3]
e_xs = np.where(e_alpha > 50)[0]
e_thickness_px = e_xs.max() - e_xs.min() + 1
print(f"Curved pipe flange thickness: {e_thickness_px} px")

# At y=130 (pipe body, above flange):
e_body_alpha = e_arr[130, :, 3]
e_body_xs = np.where(e_body_alpha > 50)[0]
e_body_px = e_body_xs.max() - e_body_xs.min() + 1
print(f"Curved pipe body thickness: {e_body_px} px")

for sc in [0.73, 0.85, 0.90, 0.95, 1.0, 1.05]:
    e_thick_units = e_thickness_px / 155.0 * sc
    print(f"  Elbow scale {sc:.2f}: flange = {e_thick_units:.3f} units, body = {e_body_px / 155.0 * sc:.3f} units")
