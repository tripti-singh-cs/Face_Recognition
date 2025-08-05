from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector 
from main import Face_Recognition_System



def main():
    win=Tk()
    app=Login(win)
    win.mainloop()


class Login:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1400x700+0+0")
        self.root.title("Face Recognition System")

       #first image
        img = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\facial-recognition_0.jpg")
        img = img.resize((500, 130), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        # Add label with image
        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=500, height=130)

        #second image
        img1 = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\facialrecognition.png")
        img1 = img1.resize((500, 130), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=500, y=0, width=500, height=130)


        #third image
        img2 = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\smart-attendance.jpg")
        img2 = img2.resize((550, 130), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl = Label(self.root, image=self.photoimg2)
        f_lbl.place(x=1000, y=0, width=500, height=130)

        #background image
        img3 = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\2-AI-invades-automobile-industry-in-2019.jpeg")
        img3 = img3.resize((1530, 710), Image.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=130, relwidth=1, relheight=1)

        title_lb1=Label(bg_img,text="FACIAL RECOGNITION ATTENDANCE MANAGEMENT SYSTEM ",font=("times new romen",33,"bold"),bg="white",fg="red")
        title_lb1.place(x=0,y=0,width=1400,height=45)

        #login frame
        login_frame = Frame(self.root, bd=2, bg="black")
        login_frame.place(x=550, y=200, width=340, height=450)

        img4 = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\LoginIconAppl.png")
        img4 = img4.resize((100, 100), Image.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)

        bg_img = Label(self.root, image=self.photoimg4,bg="black")
        bg_img.place(x=675, y=200, width=100, height=100)

        # label
        get_label=Label(login_frame, text="Get Started",font=("times new roman",20,"bold"),bg="black")
        get_label.place(x=100, y=100)

        #label
        username_lbl = Label(login_frame, text="Username", font=("times new roman", 15, "bold"), bg="black", fg="white")
        username_lbl.place(x=70, y=120)

        self.txtuser = ttk.Entry(login_frame, font=("times new roman", 15, "bold"))
        self.txtuser.place(x=50, y=150, width=240)

        #label
        password_label = Label(login_frame, text="Password", font=("times new roman", 15, "bold"), bg="black", fg="white")
        password_label.place(x=70, y=200)   
        self.txtpass = ttk.Entry(login_frame, font=("times new roman", 15, "bold"), show='*')
        self.txtpass.place(x=50, y=230, width=240)

        #==============icon image=================
        img5 = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\LoginIconAppl.png")
        img5 = img5.resize((25, 25), Image.LANCZOS)
        self.photoimg5 = ImageTk.PhotoImage(img5)

        bg_img = Label(self.root, image=self.photoimg5,bg="black",borderwidth=0)
        bg_img.place(x=600, y=323, width=25, height=25)

        img6 = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\lock-512.png")
        img6 = img6.resize((25, 25), Image.LANCZOS)
        self.photoimg6 = ImageTk.PhotoImage(img6)

        bg_img = Label(self.root, image=self.photoimg6,bg="black",borderwidth=0)
        bg_img.place(x=600, y=405, width=25, height=25)

        #login button
        login_button = Button(login_frame,command=self.login, text="Login", font=("times new roman", 15, "bold"), bg="red", fg="white",bd=3,relief=RIDGE, activeforeground="white", activebackground="red")
        login_button.place(x=100, y=280, width=150, height=35)

        #=================register button=================
        registerbtn = Button(login_frame, text="New user register",command=self.rigister_window, font=("times new roman", 13, "bold"), bg="black", fg="white",borderwidth=0, activeforeground="white", activebackground="black")
        registerbtn.place(x=20, y=330, width=160)

        #=================forget password button=================
        forgetbtn = Button(login_frame, text="Forget Pasword",command=self.forget_password, font=("times new roman", 13, "bold"), bg="black", fg="white",borderwidth=0, activeforeground="white", activebackground="black")
        forgetbtn.place(x=15, y=350, width=160, height=35)


    def rigister_window(self):
        self.new_window = Toplevel(self.root)
        self.app = Register(self.new_window)
        # self.root.withdraw()    

    #================function================
    def login(self):
        if self.txtuser.get() == "" or self.txtuser.get() == "":
            messagebox.showerror("Error", "All fields are required")
        elif self.txtuser.get()== "kapu" and self.txtpass.get() == "1234":
            messagebox.showinfo("Success", "Welcome to Face Recognition System")
        else:
            conn = mysql.connector.connect(host="localhost", username="root", password="Triptisingh@845106", database="register")
            my_cursor = conn.cursor()
            my_cursor.execute("select * from register_table where email=%s and password=%s", (self.txtuser.get(), self.txtpass.get()))
            row = my_cursor.fetchone()
            if row == None:
                messagebox.showinfo("Error", "Invalid Username and Password")
            else:
                open_main = messagebox.askyesno("yes no", "Access only admin")
                if open_main > 0:
                    self.new_window = Toplevel(self.root)
                    self.app = Face_Recognition_System(self.new_window)
                else:
                    if not open_main:
                        return  
            conn.commit()
            conn.close()

#==================reset password function=================
    
    def reset_data(self):
        if self.security_ques_combo.get() == "Select":
            messagebox.showerror("Error", "Please select a security question",parent=self.root2)
        elif self.answer_entry.get() == "":
            messagebox.showerror("Error", "Please enter the answer",parent=self.root2)
        elif self.new_password_entry.get() == "":
            messagebox.showerror("Error", "Please enter the new password",parent=self.root2)
        else:
            conn = mysql.connector.connect(host="localhost", username="root", password="Triptisingh@845106", database="register")
            my_cursor = conn.cursor()
            query = ("SELECT * FROM register_table WHERE email=%s AND security_ques=%s AND securityA=%s")
            value = (self.txtuser.get(), self.security_ques_combo.get(), self.answer_entry.get())
            my_cursor.execute(query, value)
            row = my_cursor.fetchone()
            if row is None:
                messagebox.showerror("Error", "Invalid security question or answer",parent=self.root2)
            else:
                query = ("UPDATE register_table SET password=%s WHERE email=%s")
                value = (self.new_password_entry.get(), self.txtuser.get())
                my_cursor.execute(query, value)
                conn.commit()
                conn.close()
                messagebox.showinfo("Success", "Your password has been reset successfully",parent=self.root2)
                self.root2.destroy()


       
               

#=========================forget password function=================
    def forget_password(self):
        if self.txtuser.get() == "":
            messagebox.showerror("Error", "Please enter your email to reset password")
        else:
            conn = mysql.connector.connect(host="localhost", username="root", password="Triptisingh@845106", database="register")
            my_cursor = conn.cursor()
            query = ("select * from register_table where email=%s")
            value = (self.txtuser.get(),)
            my_cursor.execute(query, value)
            row = my_cursor.fetchone()
            if row == None:
                messagebox.showerror("Error", "Please enter valid email to reset password")
            else:
                conn.close()        
                self.root2 = Toplevel()
                self.root2.title("Forget Password")
                self.root2.geometry("350x450+550+230")

                #label
                forget_lbl = Label(self.root2, text="Forget Password", font=("times new roman", 20, "bold"), bg="white", fg="red")
                forget_lbl.place(x=0, y=0, width=350, height=50)

                #label
                security_ques_lbl = Label(self.root2, text="Security Question", font=("times new roman", 15, "bold"), bg="white", fg="black")
                security_ques_lbl.place(x=50, y=70)
                self.security_ques_combo = ttk.Combobox(self.root2, font=("times new roman", 15, "bold"), state='readonly')
                self.security_ques_combo['values'] = ("Select", "Your Birth Place", "       Your Best Friend Name", "Your Pet Name", "Your Favourite Food")
                self.security_ques_combo.place(x=50, y=100, width=250)
                self.security_ques_combo.current(0)

                #label
                answer_lbl = Label(self.root2, text="Answer", font=("times new roman", 15, "bold"), bg="white", fg="black")
                answer_lbl.place(x=50, y=150)
                self.answer_entry = ttk.Entry(self.root2, font=("times new roman", 15, "bold"))
                self.answer_entry.place(x=50, y=180, width=250)

                #new password label
                new_password_lbl = Label(self.root2, text="New Password", font=("times new  roman", 15, "bold"), bg="white", fg="black")
                new_password_lbl.place(x=50, y=230)
                self.new_password_entry = ttk.Entry(self.root2, font=("times new roman", 15, "bold"), show='*')
                self.new_password_entry.place(x=50, y=260, width=250)

                #reset button
                reset_btn = Button(self.root2,command=self.reset_data, text="Reset",font=("times new roman", 15, "bold"), bg="green", fg="white", bd=3, relief=RIDGE, activeforeground="white", activebackground="blue")
                reset_btn.place(x=100, y=320, width=150, height=35)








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
        login_btn = Button(frame, image=self.photoimg_log,command=self.return_login, borderwidth=0, cursor="hand2", bg="white")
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

    def return_login(self):
        self.root.destroy()


if __name__ == "__main__":
    main()
            