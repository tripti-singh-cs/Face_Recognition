from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector 
import cv2
import os
import csv
from tkinter import filedialog

mydata=[]
class Attendance:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1400x700+0+0")
        self.root.title("Face Recognition System")

        #=================variables=================
        self.var_attendance_id = StringVar()
        self.var_attendance_roll = StringVar()
        self.var_attendance_name = StringVar()
        self.var_attendance_dep = StringVar()
        self.var_attendance_time = StringVar()
        self.var_attendance_date = StringVar()
        self.var_attendance_attendance = StringVar()



        #first image
        img = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\face-recognition.png")
        img = img.resize((800, 200), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        # Add label with image
        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=700, height=200)

        #second image
        img1 = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\iStock-182059956_18390_t12.jpg ")
        img1 = img1.resize((800, 200), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=700, y=0, width=700, height=200)

        #background image
        img3 = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\bg.jpg")
        img3 = img3.resize((1370, 700), Image.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=200, width=1370, height=520)

        title_lb1=Label(bg_img,text="STUDENT MANAGEMENT SYSTEM",font=("times new romen",35,"bold"),bg="white",fg="darkgreen")
        title_lb1.place(x=0,y=0,width=1530,height=45)

        main_frame=Frame(bg_img,bd=2,bg="white")
        main_frame.place(x=10,y=55,width=1500, height=600)

        #Left label frame
        Left_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE, text="Student Attendance Detail", font=("times new roman",12,"bold"))
        Left_frame.place(x=10, y=0,width=700,height=520)

        img_left = Image.open(r"C:\Users\Vishwajeet Singh\Desktop\Face\images\AdobeStock_303989091.jpeg")
        img_left = img_left.resize((720, 130), Image.LANCZOS)
        self.photoimg_left = ImageTk.PhotoImage(img_left)

        f_lbl = Label(Left_frame, image=self.photoimg_left)
        f_lbl.place(x=5, y=0, width=690, height=110)

        left_inside_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE, font=("times new roman",12,"bold"))
        left_inside_frame.place(x=10, y=130,width=695,height=300)

        #Labeland Entry
        #Attendance id
        AttendanceId_label=Label(left_inside_frame, text="AttendanceID:",font=("times new roman",13,"bold"),bg="white")
        AttendanceId_label.grid(row=0, column=0, pady=10, sticky=W)

        AttendanceId_entry=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_attendance_id,font=("times new roman",13,"bold"))
        AttendanceId_entry.grid(row=0, column=1,padx=10,sticky=W)

        #Roll no
        RollNo_label=Label(left_inside_frame, text="Roll No:",font=("times new roman",13,"bold"),bg="white")
        RollNo_label.grid(row=0, column=2, pady=10, sticky=W)

        RollNo_entry=ttk.Entry(left_inside_frame,textvariable=self.var_attendance_roll,width=20,font=("times new roman",13,"bold"))
        RollNo_entry.grid(row=0, column=3,padx=10,sticky=W)

        #Name
        Name_label=Label(left_inside_frame, text="Name:",font=("times new roman",13,"bold"),bg="white")
        Name_label.grid(row=1, column=0, pady=10, sticky=W)
        Name_entry=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_attendance_name,font=("times new roman",13,"bold"))
        Name_entry.grid(row=1, column=1,padx=10,sticky=W)

        #Department
        Department_label=Label(left_inside_frame, text="Department:",font=("times new roman",13,"bold"),bg="white")
        Department_label.grid(row=1, column=2, pady=10, sticky=W)   
        Department_entry=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_attendance_dep,font=("times new roman",13,"bold"))
        Department_entry.grid(row=1, column=3,padx=10,sticky=W)

        #Time
        Time_label=Label(left_inside_frame, text="Time:",font=("times new roman",13,"bold"),bg="white")
        Time_label.grid(row=2, column=0, pady=10, sticky=W)
        Time_entry=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_attendance_time,font=("times new roman",13,"bold"))
        Time_entry.grid(row=2, column=1,padx=10,sticky=W)

        #Date
        Date_label=Label(left_inside_frame, text="Date:",font=("times new roman",13,"bold"),bg="white")
        Date_label.grid(row=2, column=2, pady=10, sticky=W)
        Date_entry=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_attendance_date,font=("times new roman",13,"bold"))
        Date_entry.grid(row=2, column=3,padx=10,sticky=W)

        #Attendance Status
        Status_label=Label(left_inside_frame, text="Status:",font=("times new roman",13,"bold"),bg="white")
        Status_label.grid(row=3, column=0, pady=10, sticky=W)
        #Combobox for Attendance Status
        self.Attendance_status=ttk.Combobox(left_inside_frame,textvariable=self.var_attendance_attendance, font=("times new roman",13,"bold"), width=18, state="readonly")
        self.Attendance_status['values']=("Status","Present","Absent")
        self.Attendance_status.grid(row=3, column=1, padx=10, pady=10, sticky=W)
        self.Attendance_status.current(0)


         #button frame
        btn_frame=Frame(left_inside_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0,y=250,width=695,height=60)
      
        save_btn=Button(btn_frame,text="Import csv",command=self.importCsv,width=15,font=("times new roman",13,"bold"),bg="blue",fg="white")
        save_btn.grid(row=0,column=0)

        update_btn=Button(btn_frame,text="Export csv",command=self.exportCsv,width=17,font=("times new roman",13,"bold"),bg="blue",fg="white")
        update_btn.grid(row=0,column=1)

        delete_btn=Button(btn_frame,text="Delete",width=17,font=("times new roman",13,"bold"),bg="blue",fg="white")
        delete_btn.grid(row=0,column=2)

        reset_btn=Button(btn_frame,text="Reset",command=self.reset_data,width=17,font=("times new roman",13,"bold"),bg="blue",fg="white")
        reset_btn.grid(row=0,column=3)



        #Right label frame
        Right_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE, text="Attendance Detail", font=("times new roman",12,"bold"))
        Right_frame.place(x=720, y=0,width=620,height=450)
    

        table_frame=Frame(Right_frame,bd=2,relief=RIDGE,bg="white")
        table_frame.place(x=5,y=5,width=606,height=400)

        Scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        Scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.AttendanceReportTable=ttk.Treeview(table_frame,column=("id","roll","name","dep","time","date","attendence"),xscrollcommand=Scroll_x.set,yscrollcommand=Scroll_y.set)

        Scroll_x.pack(side=BOTTOM,fill=X)
        Scroll_y.pack(side=RIGHT,fill=Y)
        Scroll_x.config(command=self.AttendanceReportTable.xview)
        Scroll_y.config(command=self.AttendanceReportTable.yview)

        self.AttendanceReportTable.heading("id",text="Attendance Id")
        self.AttendanceReportTable.heading("roll",text="Roll No")
        self.AttendanceReportTable.heading("name",text="Name")
        self.AttendanceReportTable.heading("dep",text="Department")
        self.AttendanceReportTable.heading("time",text="Time")
        self.AttendanceReportTable.heading("date",text="Date")
        self.AttendanceReportTable.heading("attendence",text="Attendance Status")

        self.AttendanceReportTable['show'] = 'headings'

        self.AttendanceReportTable.column("id",width=100)
        self.AttendanceReportTable.column("roll",width=100)
        self.AttendanceReportTable.column("name",width=100)
        self.AttendanceReportTable.column("dep",width=100)
        self.AttendanceReportTable.column("time",width=100)
        self.AttendanceReportTable.column("date",width=100)
        self.AttendanceReportTable.column("attendence",width=100)
        

        self.AttendanceReportTable.pack(fill=BOTH,expand=1)
        self.AttendanceReportTable.bind("<ButtonRelease>", self.get_cursor)
        # self.fetch_data()


    def fetch_data(self,rows):
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
        for i in rows:
            self.AttendanceReportTable.insert("", END, values=i)


    #import csv file    
    def importCsv(self):
        global mydata
        mydata.clear()
        fln= filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV", filetypes=(("CSV File", "*.csv"), ("All Files", "*.*")),parent=self.root)
        with open(fln) as myfile:
            csvreader = csv.reader(myfile, delimiter=",")
            mydata.clear()
            for i in csvreader:
                mydata.append(i)
            self.fetch_data(mydata)

    #export csv file
    def exportCsv(self):
        try:  
            if len(mydata) < 1:
                messagebox.showerror("No Data", "No data found to export", parent=self.root)
                return False
            fln = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Open CSV", filetypes=(("CSV File", "*.csv"), ("All Files", "*.*")), parent=self.root)
            with open(fln, mode='w', newline='') as myfile:
                csvwriter = csv.writer(myfile, delimiter=',')
                for i in mydata:
                    csvwriter.writerow(i)
            messagebox.showinfo("Data Exported", "Your data exported to " + os.path.basename(fln) + " successfully")
        except Exception as e:
            messagebox.showerror("Error", f"Error due to {str(e)}", parent=self.root)       


    def get_cursor(self, event=""):
        cursor_row = self.AttendanceReportTable.focus()
        content = self.AttendanceReportTable.item(cursor_row)
        row = content['values']

        self.var_attendance_id.set(row[0])
        self.var_attendance_roll.set(row[1])
        self.var_attendance_name.set(row[2])
        self.var_attendance_dep.set(row[3])
        self.var_attendance_time.set(row[4])
        self.var_attendance_date.set(row[5])
        self.var_attendance_attendance.set(row[6])

    def reset_data(self):
        self.var_attendance_id.set("")
        self.var_attendance_roll.set("")
        self.var_attendance_name.set("")
        self.var_attendance_dep.set("")
        self.var_attendance_time.set("")
        self.var_attendance_date.set("")
        self.var_attendance_attendance.set("Status")
        self.fetch_data(mydata)    



if __name__ == "__main__":

    root = Tk()
    obj = Attendance(root)
    root.mainloop()         