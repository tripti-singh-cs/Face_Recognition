from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector 
from time import strftime
from datetime import datetime
import cv2
import os
import numpy as np




class Help:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")


        title_lb1=Label(self.root,text="HELP DESK",font=("times new romen",35,"bold"),bg="white",fg="blue")
        title_lb1.place(x=0,y=0,width=1530,height=45)


        img_top = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\1_5TRuG7tG0KrZJXKoFtHlSg.jpeg")
        img_top = img_top.resize((1530, 650), Image.LANCZOS)
        self.photoimg_top = ImageTk.PhotoImage(img_top)

        f_lbl = Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0, y=55, width=1530, height=650)

        dev_label=Label(f_lbl, text="Email:triptisinghh897@gmail.com",font=("times new roman",20,"bold"),fg="blue",bg="white")
        dev_label.place(x=550, y=220)



if __name__ == "__main__":
    root = Tk()
    obj = Help(root)
    root.mainloop()   