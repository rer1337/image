from customtkinter import *
from PIL import Image

root = CTk()
root.geometry('100x150')
root.title('Fruity Ass Dog')

img1 = Image.open('fruityassdog.jpg')
img2 = Image.open('pig.jpg')

img1_ctk = CTkImage(light_image=img1, size=(100, 100))
img2_ctk = CTkImage(light_image=img2, size=(100, 100))

current_image = 0

label = CTkLabel(root, text='', image=img1_ctk)
label.pack()

def switch():
    global current_image
    current_image = 1 - current_image
    if current_image == 0:
        label.configure(image=img1_ctk)
    else:
        label.configure(image=img2_ctk)

button = CTkButton(root, text='Switch', command=switch)
button.pack(pady=15)

root.mainloop()
