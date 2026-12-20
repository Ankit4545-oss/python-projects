import random
import string
def generate_password(lenght):
    characters = string.ascii_letters +\
        string.digits+string.punctuation
    password = " "
    for i in range(lenght):
        password += random.choice(characters)
        return password

#Main programm
print("-----Random Password Generator-----")
try:
    length = int(input("Enter Password Length : "))
    if length<4:
        print("Length should be atleast 4! ")
    else:
        pwd = generate_password(length)
        print("Generate Password : ", pwd)
except:
    print("Please Enter a valid number : ")
