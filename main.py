
import qrcode

data = "https://github.com/YOUR_USERNAME/worksheet-13b"

img = qrcode.make(data)

img.save("qr_basic.png")

print("GitHub QR code generated successfully!")
