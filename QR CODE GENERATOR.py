import qrcode
from PIL import Image
#Function to generate Qr code
def generate_qr(data,filename = "qrcode.png"):
    if not data.strip():
        print("Please enter some text or url!: ")
        return
    #create qr code object
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size =10,
        border = 4
    )
    qr.add_data(data)
    qr.make(fit=True)
    #Create image 
    img = qr.make_image(fill_color ="black", back_color ="white")
    img.save(filename)
    print(f"QR code generated successfully! Saved as {filename}")

#Main programm
print(f"\n-----QR Code Generator-----")
print("1. Enter text or url ")
print("2. Generate qr code ")
print("3. Exit")
choice = input("Enter your choice (1-3)")
if choice == "1":
    data = input("Enter text or url: ")
    generate_qr(data)
elif choice == "2":
    data = input("Enter text or url: ")
    filename = input("Enter filenmae(e.g. myqr.png): ")
    generate_qr(data,filename)
elif choice == "3":
    print("Exit")
else:
    print("Invalid choice! please enter(1-3)")

