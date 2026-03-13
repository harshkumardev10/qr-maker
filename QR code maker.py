import qrcode 

url = input("Enter Text or url :")

img = qrcode.make(url)

img.save('bittuji.jpg')
print('qrcode created successfully')