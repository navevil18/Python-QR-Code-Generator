import qrcode

data = "https://www.youtube.com"
qr = qrcode.QRCode(version=1, box_size=10, border=5)


qr.add_data(data)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="White")

img.save("qrcode1.png")

print("QR Code generator and saved")
