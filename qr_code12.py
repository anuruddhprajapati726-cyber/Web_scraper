import qrcode
from PIL import Image

qr = qrcode.QRCode(version = 1,
                   error_correction=qrcode.constants.ERROR_CORRECT_H,
                   box_size=10,border=4)
qr.add_data("https://www.instagram.com/_anuruddh_0014?igsh=Njltaml1Ym93a29y")
qr.make(fit=True)
img = qr.make_image(fill_color="red", back_color="blue")
img.save("Insta_profile.png")