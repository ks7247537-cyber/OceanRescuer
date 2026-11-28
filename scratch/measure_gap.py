from PIL import Image
import numpy as np

for sc in [73, 80, 83, 85, 88]:
    img = Image.open(f'scratch/test_conn_{sc}.png')
    arr = np.array(img)
    # Check vertical strip around X=150 (the pipe column), Y=160..185 (around the yellow line at Y=172)
    # Check if there are background pixels (alpha of pipes is 0) in this column:
    # Background color is (0, 40, 80)
    col_pixels = arr[160:185, 150, :]
    # pipe has blue/cyan color, background is dark (0, 40, 80)
    is_bg = (col_pixels[:, 0] == 0) & (col_pixels[:, 1] == 40) & (col_pixels[:, 2] == 80)
    gap_pixels = np.sum(is_bg)
    print(f"Scale {sc/100:.2f}: gap rows along centerline = {gap_pixels} pixels!")
