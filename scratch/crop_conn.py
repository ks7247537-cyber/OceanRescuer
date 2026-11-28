from PIL import Image
import numpy as np

img = Image.open('scratch/test_conn_73.png')
crop = img.crop((100, 140, 200, 205))
crop.save('scratch/conn_73_crop.png')

img85 = Image.open('scratch/test_conn_85.png')
crop85 = img85.crop((100, 140, 200, 205))
crop85.save('scratch/conn_85_crop.png')

print("Crops saved!")
