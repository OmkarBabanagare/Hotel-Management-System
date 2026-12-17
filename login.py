from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk  # Import ImageTk and Image
from tkinter import messagebox


class LoginWindow:
    def __init__(self, root):  # Corrected constructor method
        self.root = root       
        self.root.title("Login")
        self.root.geometry("1450x800+0+0")

        # Load and set background image
        self.bg = ImageTk.PhotoImage(Image.open(r"C:\Users\HP\OneDrive\Desktop\HMS\515205255.jpg"))

        # Create Label to display the image
        bg_label = Label(self.root, image=self.bg)
        bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        # Create a frame for the login window
        frame = Frame(self.root, bg="black")
        frame.place(x=610, y=170, width=340, height=450)

        # Load and resize profile image
        img1 = Image.open(r"C:\Users\HP\OneDrive\Desktop\HMS\515205255.jpg")
        img1 = img1.resize((100, 100), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        # Profile image label
        lblimg1 = Label(self.root, image=self.photoimg1, bg="black", borderwidth=0)
        lblimg1.place(x=730, y=175, width=100, height=100)

        get_str = Label(frame, text="Get started", font=("times new roman", 20, "bold"), fg="white", bg="black")
        get_str.place(x=95, y=100)

        # Username Label
        username_label = Label(frame, text="Username", font=("times new roman", 15, "bold"), fg="white", bg="black")
        username_label.place(x=70, y=155)

        self.txtuser = ttk.Entry(frame, font=("times new roman", 15, "bold"))
        self.txtuser.place(x=40, y=180, width=270)

        # Password Label
        password_label = Label(frame, text="Password", font=("times new roman", 15, "bold"), fg="white", bg="black")
        password_label.place(x=70, y=225)

        self.txtpass = ttk.Entry(frame, font=("times new roman", 15, "bold"), show="*")  # Password masking
        self.txtpass.place(x=40, y=250, width=270)

        # Load and resize username icon
        img2 = Image.open(r"C:\Users\HP\OneDrive\Desktop\HMS\515205255.jpg")
        img2 = img2.resize((25, 25), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        # Username icon label
        lblimg2 = Label(self.root, image=self.photoimg2, bg="black", borderwidth=0)
        lblimg2.place(x=650, y=323, width=25, height=25)

        # Load and resize password icon
        img3 = Image.open(r"C:\Users\HP\OneDrive\Desktop\HMS\515205255.jpg")
        img3 = img3.resize((25, 25), Image.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        # Password icon label
        lblimg3 = Label(self.root, image=self.photoimg3, bg="black", borderwidth=0)
        lblimg3.place(x=650, y=397, width=25, height=25)

        # Login button
        loginbtn = Button(frame, command=self.login, text="Login", font=("times new roman", 13, "bold"), bd=3,
                          relief=RIDGE, fg="white", bg="red", activeforeground="white", activebackground="red")
        loginbtn.place(x=110, y=300, width=110, height=35)

        # Register button
        registerbtn = Button(frame, text="New User Register", font=("times new roman", 12, "bold"), borderwidth=0,
                             fg="white", bg="black", activeforeground="white", activebackground="black")
        registerbtn.place(x=15, y=350, width=150)

        # Forget Password button
        forgetpasswordbtn = Button(frame, text="Forgot Password?", font=("times new roman", 12, "bold"), borderwidth=0,
                                   fg="white", bg="black", activeforeground="white", activebackground="black")
        forgetpasswordbtn.place(x=10, y=370, width=150)

    def login(self):
        username = self.txtuser.get()
        password = self.txtpass.get()

        if username == "" or password == "":
            messagebox.showerror("Error", "All fields are required")
        elif username == "ajinkya" and password == "202526":
            messagebox.showinfo("Success", "Welcome to the project")
        else:
            messagebox.showerror("Invalid", "Invalid username & password")


if __name__ == "__main__":
    root = Tk()
    app = LoginWindow(root)  
    root.mainloop()
