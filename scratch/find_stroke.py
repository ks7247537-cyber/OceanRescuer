from PIL import Image
import numpy as np

img = Image.open('C:/Users/khush/.gemini/antigravity/brain/6bc7d02b-2bac-425d-858a-b96f7499eae9/.user_uploaded/media_1795890271715_949c3396.jpg')
arr = np.array(img)

# Neon green stroke:
mask = (arr[:, :, 1] > 200) & (arr[:, :, 0] < 80) & (arr[:, :, 2] > 100) & (arr[:, :, 2] < 200)
# Look at image near x=400..550, y=200..350:
roi = arr[200:350, 400:550]
# Find max green in roi:
g_chan = roi[:, :, 1]
print("Max green in ROI:", g_chan.max())
# Print color of the drawn circle in this region:
for y in range(0, 150, 10):
    for x in range(0, 150, 10):
        r, g, b = roi[y, x, :3]
        if g > 180 and g > r + 50 and g > b + 20:
            print(f"Neon green pixel at ({400+x}, {200+y}): R={r}, G={g}, B={b}")
