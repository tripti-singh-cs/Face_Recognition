# from tkinter import *
# from tkinter import ttk
# from PIL import Image, ImageTk
# from tkinter import messagebox
# from time import strftime
# from datetime import datetime
# import os
# import webbrowser
# import mysql.connector
# import numpy as np




# class Developer:
#     def __init__(self, root):
#         self.root = root
#         self.root.geometry("1530x790+0+0")
#         self.root.title("Face Recognition System")


#         title_lb1=Label(self.root,text="DEVELOPER",font=("times new romen",35,"bold"),bg="white",fg="blue")
#         title_lb1.place(x=0,y=0,width=1530,height=45)


#         img_top = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\dev.jpg")
#         img_top = img_top.resize((1530, 650), Image.LANCZOS)
#         self.photoimg_top = ImageTk.PhotoImage(img_top)

#         f_lbl = Label(self.root, image=self.photoimg_top)
#         f_lbl.place(x=0, y=55, width=1530, height=650)

#         #main frame
#         main_frame=Frame(f_lbl,bd=2,bg="white")
#         main_frame.place(x=850,y=0,width=500, height=550)

#         #top image
#         img_top1 = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\my_pic.jpg")
#         img_top1 = img_top1.resize((200, 200), Image.LANCZOS)
#         self.photoimg_top1 = ImageTk.PhotoImage(img_top1)

#         f_lbl = Label(main_frame, image=self.photoimg_top1)
#         f_lbl.place(x=300, y=0, width=200, height=200)

#         # developer info
#         dev_label=Label(main_frame, text="Hello m name is Tripti",font=("times new roman",20,"bold"),fg="blue",bg="white")
#         dev_label.place(x=0, y=5)

#         dev_label=Label(main_frame, text="I am full stack developer",font=("times new roman",20,"bold"),fg="blue",bg="white")
#         dev_label.place(x=0, y=40)

#         img2 = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\KPIs-and-Agile-software-development-metrics-for-teams-1.jpg")
#         img2 = img2.resize((500, 380), Image.LANCZOS)
#         self.photoimg2 = ImageTk.PhotoImage(img2)

#         f_lbl = Label(main_frame, image=self.photoimg2)
#         f_lbl.place(x=0, y=210, width=500, height=340)



    
#         #     # Add a button to return to the main window
#         #     back_button = Button(main_frame, text="Back to Main", command=self.return_main, font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
#         #     back_button.place(x=150, y=500, width=200, height=40)

#         # def return_main(self):
#         #     self.root.destroy()




# if __name__ == "__main__":
#     root = Tk()
#     obj = Developer(root)
#     root.mainloop()        














from tkinter import *
from PIL import Image, ImageTk
import webbrowser
import subprocess
import os
from tkinter import messagebox


class Developer:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Developer Profile")

        # Header
        title_lb1 = Label(self.root, text="DEVELOPER", font=("times new roman", 35, "bold"), bg="white", fg="blue")
        title_lb1.place(x=0, y=0, width=1530, height=45)

        # Top Banner Image
        img_top = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\dev.jpg")
        img_top = img_top.resize((1530, 700), Image.LANCZOS)
        self.photoimg_top = ImageTk.PhotoImage(img_top)

        banner_lbl = Label(self.root, image=self.photoimg_top)
        banner_lbl.place(x=0, y=45, width=1530, height=700)

        # Main Frame
        main_frame = Frame(self.root, bd=2, bg="white")
        main_frame.place(x=20, y=50, width=1340, height=650)

        # Profile Image
        img_profile = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\my_pic.jpg")
        img_profile = img_profile.resize((240, 250), Image.LANCZOS)
        self.photoimg_profile = ImageTk.PhotoImage(img_profile)

        profile_lbl = Label(main_frame, image=self.photoimg_profile)
        profile_lbl.place(x=5, y=20, width=240, height=250)

        # Developer Info
        dev_name = Label(main_frame, text="👩‍💻 Tripti Singh", font=("times new roman", 25, "bold"), fg="black", bg="white")
        dev_name.place(x=250, y=30)

        dev_role = Label(main_frame, text="💼 Full Stack Developer", font=("times new roman", 20), fg="gray", bg="white")
        dev_role.place(x=250, y=80)

        skills = Label(main_frame, text="🛠️ Skills: Python, Tkinter, MySQL, OpenCV, React", font=("times new roman", 15), fg="black", bg="white")
        skills.place(x=250, y=130)
        contact_info = Label(main_frame, text="📞 Contact: +91 1234567890", font=("times new roman", 15), fg="black", bg="white")
        contact_info.place(x=250, y=170)


        # Clickable Links
        def open_github(event):
            webbrowser.open_new("https://github.com/")

        def open_linkedin(event):
            webbrowser.open_new("https://www.linkedin.com/feed/")

        def open_email(event):
            webbrowser.open_new("mailto:triptisinghh897@gmail.com")

        github = Label(main_frame, text="GitHub: https://github.com/", font=("times new roman", 15, "underline"), fg="blue", bg="white", cursor="hand2")
        github.place(x=250, y=170)
        github.bind("<Button-1>", open_github)

        linkedin = Label(main_frame, text="LinkedIn: https://www.linkedin.com/feed/", font=("times new roman", 15, "underline"), fg="blue", bg="white", cursor="hand2")
        linkedin.place(x=250, y=200)
        linkedin.bind("<Button-1>", open_linkedin)

        email = Label(main_frame, text="Email: triptisinghh897@gmail.com", font=("times new roman", 15, "underline"), fg="blue", bg="white", cursor="hand2")
        email.place(x=250, y=230)
        email.bind("<Button-1>", open_email)

        contact_info = Label(main_frame, text="📞 Contact: +91 1234567890", font=("times new roman", 15), fg="black", bg="white")
        contact_info.place(x=250, y=260)


        # Project Image
        img_project = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\KPIs-and-Agile-software-development-metrics-for-teams-1.jpg")
        img_project = img_project.resize((500, 350), Image.LANCZOS)
        self.photoimg_project = ImageTk.PhotoImage(img_project)

        project_lbl = Label(main_frame, image=self.photoimg_project, bg="white")
        project_lbl.place(x=820, y=30, width=500, height=350)

        project_desc = Label(main_frame, text="📂 Project: Face Recognition Attendance System", font=("times new roman", 15), fg="black", bg="white")
        project_desc.place(x=820, y=390)
        project_info = Label(main_frame, text="This project uses Python, OpenCV, and Tkinter to recognize faces and manage attendance.", font=("times new roman", 12), fg="gray", bg="white")
        project_info.place(x=820, y=420)

        main_button = Button(main_frame, text="Go to Main Page", command=self.open_main_page,
            font=("times new roman", 15, "bold"), bg="green", fg="white")
        main_button.place(x=500, y=400, width=200, height=40)

    def open_main_page(self):
        self.root.destroy()
        subprocess.Popen(["python", "main.py"])

    
        

if __name__ == "__main__":
    root = Tk()
    obj = Developer(root)
    root.mainloop()



















