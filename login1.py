from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
from hotel import HotelManagementSystem
import re

def main():
    win=Tk()
    app=login_window(win)
    win.mainloop()

class login_window:
    def __init__(self,root):
        self.root=root
        self.root.title("login")
        self.root.geometry("1550x800+0+0")

        self.combo_security_Q=StringVar()
        self.sequrity=StringVar()
        self.txt_newpass=StringVar()
        
        img = Image.open(r"D:\firstpythonapp\HMS\premium_photo-1661964071015-d97428970584.jpeg")  # Use '/' or raw string
        img = img.resize((1550, 800), Image.LANCZOS)  # Resize image
        self.bg = ImageTk.PhotoImage(img)
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

        # Title Label
        lbltitle = Label(self.root, text="HOTEL MANAGEMENT SYSTEM", bd=4, relief=RIDGE,
                         bg="black", fg="white", font=("times new roman", 40, "bold"), padx=2, pady=4)
        lbltitle.pack(side=TOP, fill=X)

        #logo
        frame=Frame(self.root,bg="snow")
        frame.place(x=610,y=170,width=340,height=450)

        img2=Image.open(r"D:\firstpythonapp\HMS\istockphoto-1255163297-612x612.jpg")
        img2=img2.resize((95,75),Image.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)
        lblimg1=Label(image=self.photoimg2,borderwidth=0,bg="white")
        lblimg1.place(x=730,y=170,width=100,height=100)

        get_str=Label(frame,text="Get Started",font=("times new roman", 20, "bold"),fg="black",bg="white")
        get_str.place(x=95,y=90)

        #lable
        username=Label(frame,text="Username",font=("times new roman", 15, "bold"),fg="black",bg="white")
        username.place(x=70,y=155)

        self.txtuser=ttk.Entry(frame,font=("times new roman", 15, "bold"))
        self.txtuser.place(x=40,y=180,width=270)

        password=Label(frame,text="Password",font=("times new roman", 15, "bold"),fg="black",bg="white")
        password.place(x=70,y=225)

        self.txtpass=ttk.Entry(frame,font=("times new roman", 15, "bold"))
        self.txtpass.place(x=40,y=250,width=270)

        #Icons images
        img3=Image.open(r"D:\firstpythonapp\HMS\istockphoto-1255163297-612x612.jpg")
        img3=img3.resize((25,25),Image.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)
        lblimg1=Label(image=self.photoimg3,borderwidth=0,bg="white")
        lblimg1.place(x=650,y=323,width=25,height=25)

        img4=Image.open(r"D:\firstpythonapp\HMS\images.png")
        img4=img4.resize((23,23),Image.LANCZOS)
        self.photoimg4=ImageTk.PhotoImage(img4)
        lblimg1=Label(image=self.photoimg4,borderwidth=0,bg="white")
        lblimg1.place(x=650,y=395,width=23,height=23)

        #login button
        loginbtn=Button(frame,command=self.login,text="Login",font=("times new roman", 15, "bold"),bd=3,relief=RIDGE,fg="white",bg="black",activeforeground="white",activebackground="green")
        loginbtn.place(x=110,y=300,width=120,height=30)

        #forget Button
        forgetbtn=Button(frame,command=self.forgot_password_window,text="Forget Password",borderwidth=0,font=("times new roman", 10, "bold"),relief=RIDGE,fg="black",bg="white",activeforeground="green",activebackground="white")
        forgetbtn.place(x=90,y=350,width=160)
    # Inside login function
    def login(self):
        if self.txtuser.get() == "" or self.txtpass.get() == "":
            messagebox.showerror("Error", "All fields required")
        else:
            conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT * FROM login WHERE username=%s AND password=%s", (
                self.txtuser.get(),
                self.txtpass.get()
            ))
            row = my_cursor.fetchone()
            
            if row is None:
                messagebox.showerror("Error", "Invalid Username & Password")
            else:
                open_main = messagebox.askyesno("Login Successful", "Proceed to Pharmacy Management System?")
                if open_main:
                    self.root.destroy()  # Close the login window
                    root = Tk()
                    HotelManagementSystem(root)  # Open the main app
                    root.mainloop()
                    
            conn.commit()
            conn.close()
            
    #reset pasword
    def reset_password(self):
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT password FROM login WHERE username=%s", (self.txtuser.get(),))
            row = my_cursor.fetchone()

            if row is None:
                messagebox.showerror("Error", "Invalid username")
            elif row[0] != self.txt_oldpass.get():
                messagebox.showerror("Error", "All fields are required")
            else:
                my_cursor.execute("UPDATE login SET password=%s WHERE username=%s", (self.txt_newpass.get(), self.txtuser.get()))
                conn.commit()
                messagebox.showinfo("Info", "Your password has been reset. Please login with the new password.")
            
            conn.close()
        except mysql.connector.Error as e:
            messagebox.showerror("Database Error", f"Error: {e}")

    #forgot password
    def forgot_password_window(self):
        if self.txtuser.get() == "":
            messagebox.showerror("Error", "Please enter the username to reset the password")
        else:
            conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
            my_cursor = conn.cursor()
            query = "SELECT * FROM login WHERE username=%s"
            value = (self.txtuser.get(),)
            my_cursor.execute(query, value)
            row = my_cursor.fetchone()

            if row is None:
                messagebox.showerror("Error", "Please enter a valid username")
            else:
                conn.close()
                self.root2 = Toplevel()
                self.root2.title("Forgot Password")
                self.root2.geometry("340x500+610+170")

                Label(self.root2, text="Forgot Password", font=("times new roman", 20, "bold"), fg="black", bg="white").place(x=0, y=10, relwidth=1)

                Label(self.root2, text="Old Password :", font=("times new roman", 15, "bold"), bg="white", fg="black").place(x=50, y=120)
                self.txt_oldpass = ttk.Entry(self.root2, font=("times new roman", 15, "bold"))
                self.txt_oldpass.place(x=50, y=150, width=250)

                Label(self.root2, text="New Password :", font=("times new roman", 15, "bold"), bg="white", fg="black").place(x=50, y=220)
                self.txt_newpass = ttk.Entry(self.root2, font=("times new roman", 15, "bold"))
                self.txt_newpass.place(x=50, y=250, width=250)

                Button(self.root2, command=self.reset_password, text="Reset", font=("times new roman", 15, "bold"), fg="white", bg="black").place(x=100, y=290, width=160)

if __name__=="__main__":
    main()