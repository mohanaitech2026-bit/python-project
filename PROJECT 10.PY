import qrcode
image=qrcode.make("mohan")
image.save("qr_code.png")
print("QR  code successfull")