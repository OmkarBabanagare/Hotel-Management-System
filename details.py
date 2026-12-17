
from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import random
from time import strftime
from datetime import datetime
import mysql.connector

class DetailsRoom:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Management System")
        self.root.geometry("1295x650+230+220")

        # ====== Title ========== 
        lbl_title = Label(self.root, text="ROOMBOOKING DETAILS", font=("times new roman", 18, "bold"), bg="black", fg="white", bd=4, relief=RIDGE)
        lbl_title.place(x=0, y=0, width=1295, height=50)

        # ====== Logo ========== 
        img2 = Image.open(r"D:\firstpythonapp\HMS\hotel.jpg")
        img2 = img2.resize((100, 46), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        lblimg = Label(self.root, image=self.photoimg2, bd=0, relief=RIDGE)
        lblimg.place(x=3, y=2, width=100, height=46)

        # ======= Labelframe ========== 
        labelframeleft = LabelFrame(self.root, bd=2, relief=RIDGE, text="New Room Add", padx=2, font=("times new roman", 14, "bold"))
        labelframeleft.place(x=5, y=50, width=540, height=350)

        # floor
        lbl_floor= Label(labelframeleft, text="Floor:", font=("arial", 12, "bold"), padx=2, pady=6)
        lbl_floor.grid(row=0, column=0, sticky=W,padx=20)
        self.var_floor=StringVar()
        entry_floor= ttk.Entry(labelframeleft,textvariable=self.var_floor, font=("arial", 13, "bold"), width=20)
        entry_floor.grid(row=0, column=1,sticky=W)

        #  Room No
        lbl_RoomNo= Label(labelframeleft, text="Room No:", font=("arial", 12, "bold"), padx=2, pady=6)
        lbl_RoomNo.grid(row=1, column=0, sticky=W,padx=20)
        self.var_roomNo=StringVar()
        entry_RoomNo= ttk.Entry(labelframeleft,textvariable=self.var_roomNo,font=("arial", 13, "bold"), width=20)
        entry_RoomNo.grid(row=1, column=1,sticky=W)

         # Room Type
        lbl_RoomType= Label(labelframeleft, text="Room Type:", font=("arial", 12, "bold"), padx=2, pady=6)
        lbl_RoomType.grid(row=2, column=0, sticky=W,padx=20)

        self.var_RoomType=StringVar()
        entry_RoomType= ttk.Entry(labelframeleft,textvariable=self.var_RoomType, font=("arial", 13, "bold"), width=20)
        entry_RoomType.grid(row=2, column=1,sticky=W)

        #================btns==========
        btn_frame = Frame(labelframeleft, bd=2, relief=RIDGE)
        btn_frame.place(x=0, y=200, width=412, height=40)

        btn_add = Button(btn_frame, text="Add",command=self.add_data, font=("arial", 12, "bold"), bg="black", fg="white", width=9)
        btn_add.grid(row=0, column=0, padx=1, pady=2)

        btn_update = Button(btn_frame, text="Update",command=self.update_data, font=("arial", 12, "bold"), bg="black", fg="white", width=9)
        btn_update.grid(row=0, column=1, padx=1, pady=2)

        btn_delete = Button(btn_frame, text="Delete",command=self.delete_data,  font=("arial", 12, "bold"), bg="black", fg="white", width=9)
        btn_delete.grid(row=0, column=2, padx=1, pady=2)

        btn_reset = Button(btn_frame, text="Reset",command=self.reset_data, font=("arial", 12, "bold"), bg="black", fg="white", width=9)
        btn_reset.grid(row=0, column=3, padx=1, pady=2)

          #============table frame search system============
        Table_Frame = LabelFrame(self.root, bd=2, relief=RIDGE, text="Show Room Details ", font=("arial",12, "bold"), padx=2)
        Table_Frame.place(x=600, y=55, width=600, height=350)

        scroll_x = ttk.Scrollbar(Table_Frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(Table_Frame, orient=VERTICAL)
        self.room_Table = ttk.Treeview(Table_Frame, column=("Floor","roomno","roomtype" ), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        
        scroll_x.config(command=self.room_Table.xview)
        scroll_y.config(command=self.room_Table.yview)

        self.room_Table.heading("Floor", text="Floor")
        self.room_Table.heading("roomno", text="Room No") 
        self.room_Table.heading("roomtype", text="Room Type")  

        self.room_Table["show"] = "headings"
        
        self.room_Table.column("Floor", width=100)
        self.room_Table.column("roomno", width=100)
        self.room_Table.column("roomtype", width=100)
        
        self.room_Table.pack(fill=BOTH, expand=1)
        self.room_Table.bind("<ButtonRelease-1>", self.get_cursor)
        self.fetch_data()
    #====ADD DATA====
    def add_data(self):
        if self.var_floor.get() == "" or self.var_RoomType.get() == "":
            messagebox.showerror("Error", "All fields are required",parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
                my_cursor = conn.cursor()
                my_cursor.execute(
    "INSERT into details  VALUES (%s, %s, %s)",
    (
        self.var_floor.get(),
        self.var_roomNo.get(),
        self.var_RoomType.get(),
       
    )
)

                
            
          
                
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "New Room Added Successfully", parent=self.root)
            except Exception as es:
                messagebox.showwarning("Warning", f"Something went wrong: {str(es)}", parent=self.root)

    #========= fetch data==========           
    def fetch_data(self):
        conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
        my_cursor = conn.cursor()
        my_cursor.execute("SELECT * FROM details")
        rows = my_cursor.fetchall()
        if rows:
            self.room_Table.delete(*self.room_Table.get_children())
            for row in rows:
                self.room_Table.insert("", END, values=row)
        conn.commit()
        conn.close()

    def get_cursor(self, event=""):
        cursor_row = self.room_Table.focus()
        content = self.room_Table.item(cursor_row)
        row = content["values"]
        self.var_floor.set(row[0]),
        self.var_roomNo.set(row[1]),
        self.var_RoomType.set(row[2]),

    #====update=======
    def update_data(self):
        if self.var_floor.get() == "":
            messagebox.showerror("Error", "Please enter Floor number", parent=self.root)
        else:
            conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
            my_cursor = conn.cursor()
            my_cursor.execute("update details set Floor=%s, roomtype=%s where roomno=%s", (
             self.var_floor.get(),
             self.var_RoomType.get(),
             self.var_roomNo.get(),
                
                
            ))
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Update", " New Room details have been updated successfully", parent=self.root)
       
      #====delete===
    def delete_data(self):
        m_delete = messagebox.askyesno("Hotel Management System", "Do you want to delete this Room Details?", parent=self.root)
        if m_delete > 0:
            conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
            my_cursor = conn.cursor()
            query = "delete from details where roomno=%s"
            value = (self.var_roomNo.get(),)
            my_cursor.execute(query, value)
        else:
            if not m_delete:
                return
        conn.commit()
        self.fetch_data()
        conn.close() 

    def reset_data(self):
        self.var_floor.set(""),
        self.var_roomNo.set(""),
        self.var_RoomType.set(""),  
if __name__ == "__main__":
    root = Tk()
    obj = DetailsRoom(root)
    root.mainloop()