from PIL import Image

# Crop around Col 2..5, Row 1..3
# tile_px = 150
# x: [2.5*150, 4.5*150] = [375, 675]
# y: [(4.5-2.5)*150, (4.5-0.5)*150] = [300, 600]

for sc in [73, 85, 86, 100]:
    img = Image.open(f'scratch/l6_scale_{sc}.png')
    crop = img.crop((400, 250, 650, 550))
    crop.save(f'scratch/crop_l6_{sc}.png')
    print(f"Saved crop for {sc}")
