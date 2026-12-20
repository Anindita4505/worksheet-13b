
import qrcode
from PIL import Image, ImageDraw

# The information stored inside the QR code
data = "https://github.com/Anindita4505/worksheet-13b.git"

# Step 1: Generate the QR code using qrcode
qr_img = qrcode.make(data).convert("RGB")

# Step 2: Create a larger white image using Pillow
canvas = Image.new(
    "RGB",
    (qr_img.width, qr_img.height + 70),
    "white"
)

# Step 3: Place the QR code on the canvas
canvas.paste(qr_img, (0, 0))

# Step 4: Create a drawing object
draw = ImageDraw.Draw(canvas)

# Step 5: Write a caption underneath the QR code
caption = "SCAN TO VISIT MY GITHUB"

bbox = draw.textbbox((0, 0), caption)
text_width = bbox[2] - bbox[0]

x = (canvas.width - text_width) // 2
y = qr_img.height + 20

draw.text((x, y), caption, fill="black")

# Step 6: Save the final combined image
canvas.save("qr_with_caption.png")

print("Combined QR code created successfully!")
