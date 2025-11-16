from tkinter import*
from PIL import Image, ImageTk

root = Tk()
root.title('image')
root.geometry('400x400')

upload = Image.open("subaru.jpeg")

image = ImageTk.PhotoImage(upload)

label = Label(root, image=image, height = 350, Width = 300)
label.place(x=40,y=10)
label2 = Label(root, text="add this shit")
label2.place(x=40,y=360)

root.mainloop()