
from PIL import Image

im = Image.open("output.jpg")

print("Original size:", im.size)

im.thumbnail((400, 400))

im.save("pillow_resized.png")

print("Resized image saved successfully!")
print("New size:", im.size)
