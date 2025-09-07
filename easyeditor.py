from customtkinter import *
from PIL import Image, ImageFilter, ImageEnhance
from matplotlib.textpath import text_to_path

root = CTk()
root.geometry('600x500')
root.title('editor')

img1 = Image.open('fruityassdog.jpg')
img2 = Image.open('pig.jpg')

img1_ctk = CTkImage(light_image=img1, size=(300, 300))
img2_ctk = CTkImage(light_image=img2, size=(200, 200))

label_img = CTkLabel(root, text='', image=img1_ctk)
label_img.pack()

set_frame = CTkFrame(root)
set_frame.pack(side="bottom",pady=20)

angle_img=0

def rotate_image():
    global angle_img, img1, img1_ctk
    if angle_img < 360:
        angle_img += 90
    else:
        angle_img = 0
    
    img1_rotated = img1.rotate(angle_img)
    img1_ctk = CTkImage(light_image=img1_rotated, size=(300, 300))
    label_img.configure(image=img1_ctk)

def block_white():
    global img1
    img1 = img1.convert('L')
    img1_ctk.configure(light_image=img1)
    label_img.configure(image=img1_ctk)

def blur_img():
    global img1
    img1 = img1.filter(ImageFilter.BLUR)
    img1_ctk.configure(light_image=img1)
    label_img.configure(image=img1_ctk)
    
def enchance_contrast(value):
    global img1
    enhancer = ImageEnhance.Contrast(img1)
    img1 = enhancer.enhance(value/50)
    img1_ctk.configure(light_image=img1)
    label_img.configure(image=img1_ctk)
    
btn_rotate = CTkButton(set_frame, text='+90', command=rotate_image)
btn_rotate.grid(row=0,column=0,padx=10)

btn_l = CTkButton(set_frame, text=':P', command=block_white)
btn_l.grid(row=0,column=1,padx=10)

btn_blur = CTkButton(set_frame, text='blur', command=blur_img)
btn_blur.grid(row=0,column=2,padx=10)

label = CTkLabel(set_frame, text='contrast')
label.grid(row=1,column=0)

slide_enchance = CTkSlider(set_frame, from_=0, to=100, command=enchance_contrast)
slide_enchance.grid(row=1,column=1,pady=5)

root.mainloop()
