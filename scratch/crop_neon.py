from PIL import Image

img = Image.open('C:/Users/khush/.gemini/antigravity/brain/6bc7d02b-2bac-425d-858a-b96f7499eae9/.user_uploaded/media_1795890271715_949c3396.jpg')
crop = img.crop((410, 200, 500, 290))
crop.save('scratch/exact_neon_circle.png')
print("Saved exact_neon_circle.png:", crop.size)
