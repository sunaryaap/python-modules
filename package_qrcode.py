import qrcode

# membuat qr code
img = qrcode.make('https://sunaryatech.com')

# menyimpan qr code
img.save("qr_sap.png")