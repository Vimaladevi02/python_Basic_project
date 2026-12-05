import qrcode

print("QR CODE GENERATOR")

data = input("Enter text or URL: ")

img = qrcode.make(data)

img.save("qrcode.png")

print("QR Code generated successfully!")
print("Saved as: qrcode.png")
