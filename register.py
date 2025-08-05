from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector 



class Register:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1400x710+0+0")
        self.root.title("Face Recognition System")

        #=================variables=================
        self.var_fname = StringVar()
        self.var_lname = StringVar()
        self.var_contact = StringVar()
        self.var_email = StringVar()
        self.var_security_ques = StringVar()
        self.var_securityA = StringVar()
        self.var_password = StringVar()
        self.var_confirm_password = StringVar()
        



        #background image
        img1 = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\images.jpg")
        img1 = img1.resize((1400, 712), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        bg_img = Label(self.root, image=self.photoimg1)
        bg_img.place(x=0, y=0, width=1400, height=712)

        #left image
        img2 = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\thought-good-morning-messages-LoveSove.jpg")
        img2 = img2.resize((470, 550), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        bg_img = Label(self.root, image=self.photoimg2)
        bg_img.place(x=50, y=100, width=470, height=550)

        #frame
        frame = Frame(self.root, bd=2, bg="white")
        frame.place(x=520, y=100, width=800, height=550)
        title_lbl = Label(frame, text="REGISTER HERE", font=("times new roman", 20, "bold"), bg="white", fg="green")
        title_lbl.place(x=0, y=0, width=800, height=50)

        #label
        first_name_lbl = Label(frame, text="First Name", font=("times new roman", 15, "bold"), bg="white", fg="black")
        first_name_lbl.place(x=50, y=70)
        self.first_name_entry = ttk.Entry(frame,textvariable=self.var_fname, font=("times new roman", 15, "bold"))
        self.first_name_entry.place(x=50, y=100, width=250)

        #label
        last_name_lbl = Label(frame, text="Last Name", font=("times new roman", 15, "bold"), bg="white", fg="black")
        last_name_lbl.place(x=400, y=70)    
        self.last_name_entry = ttk.Entry(frame,textvariable=self.var_lname, font=("times new roman", 15, "bold"))
        self.last_name_entry.place(x=400, y=100, width=250) 

        #label
        contact_lbl = Label(frame, text="Contact No.", font=("times new roman", 15, "bold"), bg="white", fg="black")
        contact_lbl.place(x=50, y=150)
        self.contact_entry = ttk.Entry(frame,textvariable=self.var_contact, font=("times new roman", 15, "bold"))
        self.contact_entry.place(x=50, y=180, width=250)

        #label
        email_lbl = Label(frame, text="Email", font=("times new roman", 15, "bold"), bg="white", fg="black")
        email_lbl.place(x=400, y=150)
        self.email_entry = ttk.Entry(frame,textvariable=self.var_email, font=("times new roman", 15, "bold"))
        self.email_entry.place(x=400, y=180, width=250)

        #label
        security_ques_lbl = Label(frame, text="Security Question", font=("times new roman   ", 15, "bold"), bg="white", fg="black")
        security_ques_lbl.place(x=50, y=230)    
        self.security_ques_combo = ttk.Combobox(frame,textvariable=self.var_security_ques, font=("times new roman", 15, "bold"), state='readonly')
        self.security_ques_combo['values'] = ("Select", "Your Birth Place", "Your Best Friend Name", "Your Pet Name", "Your Favourite Food")
        self.security_ques_combo.place(x=50, y=260, width=250)
        self.security_ques_combo.current(0)

        #label
        answer_lbl = Label(frame, text="Answer", font=("times new roman", 15 , "bold"), bg="white", fg="black")
        answer_lbl.place(x=400, y=230)
        self.answer_entry = ttk.Entry(frame,textvariable=self.var_securityA, font=("times new roman", 15, "bold"))
        self.answer_entry.place(x=400, y=260, width=250)

        #labe
        password_lbl = Label(frame, text="Password", font=("times new roman", 15, "bold"), bg="white", fg="black")
        password_lbl.place(x=50, y=310)
        self.password_entry = ttk.Entry(frame,textvariable=self.var_password, font=("times new roman", 15, "bold"), show='*')
        self.password_entry.place(x=50, y=340, width=250)   

        #label
        confirm_password_lbl = Label(frame, text="Confirm Password", font=("times new roman", 15, "bold"), bg="white", fg="black")
        confirm_password_lbl.place(x=400, y=310)
        self.confirm_password_entry = ttk.Entry(frame,textvariable=self.var_confirm_password, font=("times new roman", 15, "bold"), show='*')
        self.confirm_password_entry.place(x=400, y=340, width=250)

        #===============check button=================
        self.var_check = IntVar()
        check_btn = Checkbutton(frame, variable=self.var_check, text="I Agree to the Terms and Conditions", font=("times new roman", 12, "bold"), onvalue=1, offvalue=0, bg="white")
        check_btn.place(x=50, y=400)

        #register button
        img = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\register-now-button1.jpg")
        img = img.resize((200, 55), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        register_btn = Button(frame, image=self.photoimg,command=self.register_data,borderwidth=0, cursor="hand2", bg="white")
        register_btn.place(x=50, y=450, width=200, height=50)

        #login button
        img_log = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\loginpng.png")
        img_log = img_log.resize((200, 55), Image.LANCZOS)
        self.photoimg_log = ImageTk.PhotoImage(img_log)
        login_btn = Button(frame, image=self.photoimg_log, borderwidth=0, cursor="hand2", bg="white")
        login_btn.place(x=400, y=450, width=200, height=50)

        #=================functionality=================
    def register_data(self):
        if self.var_fname.get() == "" or self.var_lname.get() == "" or self.var_contact.get() == "" or self.var_email.get() == "" or self.var_security_ques.get() == "Select" or self.var_securityA.get() == "" or self.var_password.get() == "" or self.var_confirm_password.get() == "":
            messagebox.showerror("Error", "All fields are required")
        elif self.var_password.get() != self.var_confirm_password.get():
            messagebox.showerror("Error", "Password and Confirm Password should be same")
        elif self.var_check.get() == 0:
            messagebox.showerror("Error", "Please agree to the terms and conditions")
        else:
            conn = mysql.connector.connect(host="localhost", username="root", password="Triptisingh@845106", database="register")
            my_cursor = conn.cursor()
            query = "SELECT * FROM register_table WHERE email=%s"
            value=(self.var_email.get(),)
            my_cursor.execute(query, value)
            row = my_cursor.fetchone()
            if row != None:
                messagebox.showerror("Error", "User already exists, please try with another email")
            else:
                my_cursor.execute("INSERT INTO register_table (fname, lname, contact, email, security_ques, securityA, password) VALUES (%s, %s, %s, %s, %s, %s, %s)", (
                    self.var_fname.get(),
                    self.var_lname.get(),
                    self.var_contact.get(),
                    self.var_email.get(),
                    self.var_security_ques.get(),
                    self.var_securityA.get(),
                    self.var_password.get()
                ))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Registration Successful")
                       
                
                
                

                                                  




if __name__ == "__main__":
    root = Tk()
    obj = Register(root)
    root.mainloop()           