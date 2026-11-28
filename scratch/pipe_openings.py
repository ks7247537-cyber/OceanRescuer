from PIL import Image
import numpy as np

img = Image.open('Assets/Art/Pipes/curved pipe.png')
arr = np.array(img)
alpha = arr[:, :, 3]

# Check bottom row (y=165..170 in PIL):
print("X coordinates with alpha > 100 at bottom (y=168):", np.where(alpha[168, :] > 100)[0])

# Check top rows (y=0..10 in PIL):
print("X coordinates with alpha > 100 at top (y=5):", np.where(alpha[5, :] > 100)[0])

# Check left cols (x=0..10):
print("Y coordinates with alpha > 100 at left (x=7):", np.where(alpha[:, 7] > 100)[0])

# Check right cols (x=145..155):
print("Y coordinates with alpha > 100 at right (x=150):", np.where(alpha[:, 150] > 100)[0])
