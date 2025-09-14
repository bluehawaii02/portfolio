import qrcode
img = qrcode.make("https://wa.me/254713196772")
img.save("QR.png")