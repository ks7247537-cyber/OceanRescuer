from PIL import Image
import numpy as np

img = Image.open('C:/Users/khush/.gemini/antigravity/brain/6bc7d02b-2bac-425d-858a-b96f7499eae9/.user_uploaded/media_1795890271715_949c3396.jpg')
w, h = img.size
arr = np.array(img)

# Find the green circle!
# Green circle has high green, low red, low blue:
# e.g. G > 180, R < 100, B < 150
green_mask = (arr[:, :, 1] > 180) & (arr[:, :, 0] < 100) & (arr[:, :, 2] < 150)
ys, xs = np.where(green_mask)

print(f"Green circle found: X=[{xs.min()}..{xs.max()}], Y=[{ys.min()}..{ys.max()}]")

# Crop right inside the green circle
cx, cy = int((xs.min() + xs.max())/2), int((ys.min() + ys.max())/2)
rad = int(max(xs.max() - xs.min(), ys.max() - ys.min()) / 2) + 10

circle_crop = img.crop((cx - rad, cy - rad, cx + rad, cy + rad))
circle_crop.save('scratch/exact_green_circle.png')
print(f"Exact green circle saved: center=({cx}, {cy}), rad={rad}")
