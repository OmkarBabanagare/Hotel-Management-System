
from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import random
from time import strftime
from datetime import datetime
import mysql.connector

class Roombooking:
    def __init__(self, root):
        self.root = root
        self.root.title("Room Booking System")
        self.root.geometry("1295x650+230+220")

        #===variables====
        self.var_contact=StringVar()
        self.var_checkin=StringVar()
        self.var_checkout=StringVar()
        self.var_roomtype=StringVar()
        self.var_roomavailable=StringVar()
        self.var_meal=StringVar()
        self.var_noofdays=StringVar()
        self.var_paidtax=StringVar()
        self.var_actualtotal=StringVar()
        self.var_total=StringVar()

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
        labelframeleft = LabelFrame(self.root, bd=2, relief=RIDGE, text="ROOMBOOKING DETAILS", padx=2, font=("times new roman", 14, "bold"))
        labelframeleft.place(x=5, y=50, width=425, height=490)

        # ===== Labels and Entries =====
        
        # Customer Contact
        lbl_cust_contact = Label(labelframeleft, text="Customer Contact:", font=("arial", 12, "bold"), padx=2, pady=6)
        lbl_cust_contact.grid(row=0, column=0, sticky=W)

        entry_cust_contact = ttk.Entry(labelframeleft,textvariable=self.var_contact, font=("arial", 13, "bold"), width=20)
        entry_cust_contact.grid(row=0, column=1,sticky=W)

        #=====fetch data btn======
        btnFetchData = Button(labelframeleft,command=self.fetch_contact, text="Fetch Data", font=("arial", 8, "bold"), bg="black", fg="gold", width=8)
        btnFetchData.place(x=347, y=4)

       # Check-in Date
        lbl_check_in_date = Label(labelframeleft, text="Check-In Date:", font=("arial", 12, "bold"), padx=2, pady=6)
        lbl_check_in_date.grid(row=1, column=0, sticky=W)
        txt_check_in_date = ttk.Entry(labelframeleft,textvariable=self.var_checkin, font=("arial", 13, "bold"), width=29)
        txt_check_in_date.grid(row=1, column=1)

        # Check-out Date
        lbl_check_out_date = Label(labelframeleft, text="Check-Out Date:", font=("arial", 12, "bold"), padx=2, pady=6)
        lbl_check_out_date.grid(row=2, column=0, sticky=W)
        txt_check_out_date = ttk.Entry(labelframeleft,textvariable=self.var_checkout, font=("arial", 13, "bold"), width=29)
        txt_check_out_date.grid(row=2, column=1)

        # Room Type
        lbl_roomtype = Label(labelframeleft, text="Room Type:", font=("arial", 12, "bold"), padx=2, pady=6)
        lbl_roomtype.grid(row=3, column=0, sticky=W)

        conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
        my_cursor = conn.cursor()
        my_cursor.execute("SELECT roomtype FROM details")
        ide = my_cursor.fetchall()
        combo_roomtype = ttk.Combobox(labelframeleft, textvariable=self.var_roomtype, font=("arial", 13, "bold"), width=27, state="readonly")
        combo_roomtype["values"] = [i[0] for i in ide]
        if ide:
            combo_roomtype.current(0)
        combo_roomtype.grid(row=3, column=1)

        # Available Room
        lbl_available_room = Label(labelframeleft, text="Available Room:", font=("arial", 12, "bold"), padx=2, pady=6)
        lbl_available_room.grid(row=4, column=0, sticky=W)
        txt_available_room = ttk.Entry(labelframeleft,textvariable=self.var_roomavailable, font=("arial", 13, "bold"), width=29)
        txt_available_room.grid(row=4, column=1)

        conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
        my_cursor = conn.cursor()
        my_cursor.execute("SELECT roomno FROM details")
        rows = my_cursor.fetchall()
        print(rows)   # This will print the rows in console
        conn.close()
        combo_RoomNo = ttk.Combobox(labelframeleft, textvariable=self.var_roomavailable, font=("arial", 13, "bold"), width=27, state="readonly")
        combo_RoomNo["values"] = [i[0] for i in rows]
        if rows:
            combo_RoomNo.current(0)
        combo_RoomNo.grid(row=4, column=1)


        # Meal
        lbl_meal = Label(labelframeleft, text="Meal:", font=("arial", 12, "bold"), padx=2, pady=6)
        lbl_meal.grid(row=5, column=0, sticky=W)
        combo_meal = ttk.Combobox(labelframeleft,textvariable=self.var_meal, font=("arial", 13, "bold"), width=27, state="readonly")
        combo_meal["values"] = ("Breakfast", "Lunch", "Dinner")
        combo_meal.grid(row=5, column=1)

        # No. of Days
        lbl_no_of_days = Label(labelframeleft, text="No. of Days:", font=("arial", 12, "bold"), padx=2, pady=6)
        lbl_no_of_days.grid(row=6, column=0, sticky=W)
        txt_no_of_days = ttk.Entry(labelframeleft,textvariable=self.var_noofdays, font=("arial", 13, "bold"), width=29)
        txt_no_of_days.grid(row=6, column=1)

        # Paid Tax
        lbl_paid_tax = Label(labelframeleft, text="Paid Tax:", font=("arial", 12, "bold"), padx=2, pady=6)
        lbl_paid_tax.grid(row=7, column=0, sticky=W)
        txt_paid_tax = ttk.Entry(labelframeleft,textvariable=self.var_paidtax, font=("arial", 13, "bold"), width=29)
        txt_paid_tax.grid(row=7, column=1)

        # Sub Total
        lbl_sub_total = Label(labelframeleft, text="Sub Total:", font=("arial", 12, "bold"), padx=2, pady=6)
        lbl_sub_total.grid(row=8, column=0, sticky=W)
        txt_sub_total = ttk.Entry(labelframeleft,textvariable=self.var_actualtotal, font=("arial", 13, "bold"), width=29)
        txt_sub_total.grid(row=8, column=1)

        # Total Cost
        lbl_total_cost = Label(labelframeleft, text="Total Cost:", font=("arial", 12, "bold"), padx=2, pady=6)
        lbl_total_cost.grid(row=9, column=0, sticky=W)
        txt_total_cost = ttk.Entry(labelframeleft, textvariable=self.var_total,font=("arial", 13, "bold"), width=29)
        txt_total_cost.grid(row=9, column=1)

         #================bill btns==========
        btnBill = Button(labelframeleft, text="Bill",command=self.total,font=("arial", 12, "bold"), bg="black", fg="white", width=9)
        btnBill.grid(row=10, column=0, padx=1, pady=2,sticky=W)

        #================btns==========
        btn_frame = Frame(labelframeleft, bd=2, relief=RIDGE)
        btn_frame.place(x=0, y=400, width=412, height=40)

        btn_add = Button(btn_frame, text="Add",command=self.add_data, font=("arial", 12, "bold"), bg="black", fg="white", width=9)
        btn_add.grid(row=0, column=0, padx=1, pady=2)

        btn_update = Button(btn_frame, text="Update",command=self.update_data, font=("arial", 12, "bold"), bg="black", fg="white", width=9)
        btn_update.grid(row=0, column=1, padx=1, pady=2)

        btn_delete = Button(btn_frame, text="Delete",command=self.delete_data,  font=("arial", 12, "bold"), bg="black", fg="white", width=9)
        btn_delete.grid(row=0, column=2, padx=1, pady=2)

        btn_reset = Button(btn_frame, text="Reset",command=self.reset_data,  font=("arial", 12, "bold"), bg="black", fg="white", width=9)
        btn_reset.grid(row=0, column=3, padx=1, pady=2)
        
        #======right side image======
        img3 = Image.open(r"D:\firstpythonapp\HMS\bed.jpeg")
        img3 = img3.resize((520, 200), Image.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        lblimg = Label(self.root, image=self.photoimg3, bd=0, relief=RIDGE)
        lblimg.place(x=760, y=55, width=520, height=200)

        #============table frame search system============
        Table_Frame = LabelFrame(self.root, bd=2, relief=RIDGE, text="View Details and Search System", font=("arial", 12, "bold"), padx=2)
        Table_Frame.place(x=435, y=280, width=860, height=260)

        lbl_search_by = Label(Table_Frame, text="Search By:", font=("arial", 13, "bold"), bg="black", fg="white")
        lbl_search_by.grid(row=0, column=0, sticky=W, padx=2)

        self.search_var = StringVar()
        combo_search = ttk.Combobox(Table_Frame, textvariable=self.search_var, font=("arial", 13, "bold"), width=24, state="readonly")
        combo_search["values"] = ("contact", "Room")
        combo_search.grid(row=0, column=1, padx=2)

        self.txt_search = StringVar()
        txt_search = ttk.Entry(Table_Frame, textvariable=self.txt_search, font=("arial", 13, "bold"), width=24)
        txt_search.grid(row=0, column=2, padx=2)

        btn_search = Button(Table_Frame, text="Search",command=self.search_data,  font=("arial", 12, "bold"), bg="black", fg="white", width=9)
        btn_search.grid(row=0, column=3, padx=2)

        btn_show_all = Button(Table_Frame, text="Show All",command=self.fetch_data, font=("arial", 12, "bold"), bg="black", fg="white", width=9)
        btn_show_all.grid(row=0, column=4, padx=2)

        #===========show data table==================
        details_table = Frame(Table_Frame, bd=2, relief=RIDGE)
        details_table.place(x=0, y=50, width=850, height=180)

        scroll_x = ttk.Scrollbar(details_table, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(details_table, orient=VERTICAL)

        self.room_Table = ttk.Treeview(details_table, column=("Contact", "check_in", "check_out", "roomtype", "room", "meal", "noOfdays", ), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        
        scroll_x.config(command=self.room_Table.xview)
        scroll_y.config(command=self.room_Table.yview)
        
        self.room_Table.heading("Contact", text="Contact")
        self.room_Table.heading("check_in", text="Check-In")  
        self.room_Table.heading("check_out", text="Check-Out") 
        self.room_Table.heading("roomtype", text="Room Type")
        self.room_Table.heading("room", text="Room No")
        self.room_Table.heading("meal", text="Meal")
        self.room_Table.heading("noOfdays", text="NoOfdays")

        self.room_Table["show"] = "headings"
        
        self.room_Table.column("Contact", width=100)
        self.room_Table.column("check_in", width=100)
        self.room_Table.column("check_out", width=100)
        self.room_Table.column("roomtype", width=100)
        self.room_Table.column("room", width=100)
        self.room_Table.column("meal", width=100)
        self.room_Table.column("noOfdays", width=100)

        
        self.room_Table.pack(fill=BOTH, expand=1)
        self.room_Table.bind("<ButtonRelease-1>", self.get_cursor)
        self.fetch_data()

    #====ADD DATA====
    def add_data(self):
        if self.var_contact.get() == "" or self.var_checkin.get() == "":
            messagebox.showerror("Error", "All fields are required",parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
                my_cursor = conn.cursor()
                my_cursor.execute(
    "INSERT INTO room (Contact, check_in, check_out, roomtype, room, meal, noOfdays) VALUES (%s, %s, %s, %s, %s, %s, %s)",
    (
        self.var_contact.get(),
        self.var_checkin.get(),
        self.var_checkout.get(),
        self.var_roomtype.get(),
        self.var_roomavailable.get(),
        self.var_meal.get(),
        self.var_noofdays.get()
    )
)

                
            
          
                
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "ROOM BOOKED", parent=self.root)
            except Exception as es:
                messagebox.showwarning("Warning", f"Something went wrong: {str(es)}", parent=self.root)

    #========= fetch data==========           
    def fetch_data(self):
        conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
        my_cursor = conn.cursor()
        my_cursor.execute("SELECT * FROM room")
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
        self.var_contact.set(row[0])
        self.var_checkin.set(row[1])
        self.var_checkout.set(row[2])
        self.var_roomtype.set(row[3])
        self.var_roomavailable.set(row[4])
        self.var_meal.set(row[5])
        self.var_noofdays.set(row[6])
    #====update=======
    def update_data(self):
        if self.var_contact.get() == "":
            messagebox.showerror("Error", "Please enter mobile number", parent=self.root)
        else:
            conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
            my_cursor = conn.cursor()
            
            my_cursor.execute(
    "UPDATE room SET check_in=%s, check_out=%s, roomtype=%s, room=%s, meal=%s, noOfdays=%s WHERE contact=%s",
    (
        self.var_checkin.get(),
        self.var_checkout.get(),
        self.var_roomtype.get(),
        self.var_roomavailable.get(),  # <-- Goes to the 'room' column
        self.var_meal.get(),
        self.var_noofdays.get(),
        self.var_contact.get()
    )
)


            
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Update", "Room details have been updated successfully", parent=self.root)
        #====delete===
    def delete_data(self):
        m_delete = messagebox.askyesno("Hotel Management System", "Do you want to delete this customer?", parent=self.root)
        if m_delete > 0:
            conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
            my_cursor = conn.cursor()
            query = "delete from customer where Ref=%s"
            value = (self.var_meal.get(),)
            my_cursor.execute(query, value)
        else:
            if not m_delete:
                return
        conn.commit()
        self.fetch_data()
        conn.close()
        #====reset====
    def reset_data(self):
        self.var_contact.set("")
        self.var_checkin.set("")
        self.var_checkout.set("")
        self.var_roomtype.set("")
        self.var_roomavailable.set("")
        self.var_meal.set("")
        self.var_noofdays.set("")
        self.var_paidtax.set("")
        self.var_actualtotal.set("")
        self.var_total.set("")

        #====all data fetch========
    def fetch_contact(self):
        if self.var_contact.get() == "":
            messagebox.showerror("Error", "Please Enter Contact Number", parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
                my_cursor = conn.cursor()
                query = "SELECT Name, Gender, Email, Nationality, Address FROM customer WHERE Mobile=%s"
                value = (self.var_contact.get(),)
                my_cursor.execute(query, value)
                row = my_cursor.fetchone()

                if row:
                    messagebox.showinfo("Customer Details", f"Name: {row[0]}\nGender: {row[1]}\nEmail: {row[2]}\nNationality: {row[3]}\nAddress: {row[4]}", parent=self.root)
                else:
                    messagebox.showerror("Error", "This Number Not Found", parent=self.root)
            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", f"Error connecting to database: {err}", parent=self.root)
            finally:
                conn.close()    

            
            showDataframe=Frame(self.root ,bd=4,relief=RIDGE,padx=2)
            showDataframe.place(x=450,y=55,width=300,height=180)
            
            lblName=Label(showDataframe,text="Name:",font=("arial",12,"bold"))
            lblName.place(x=0,y=0)

            lbl=Label(showDataframe,text=row,font=("arial",12,"bold"))
            lbl.place(x=90,y=0)

        conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
        my_cursor = conn.cursor()
        query=("select Gender from customer Where Mobile=%s")
        value=(self.var_contact.get(),)
        my_cursor.execute(query,value)
        row=my_cursor.fetchone()

        lblGender =Label(showDataframe,text="Gender :",font=("arial",12,"bold"))
        lblGender .place(x=0,y=30)

        lbl2=Label(showDataframe,text=row,font=("arial",12,"bold"))
        lbl2.place(x=90,y=30)

        conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
        my_cursor = conn.cursor()
        query=("select Email from customer Where Mobile=%s")
        value=(self.var_contact.get(),)
        my_cursor.execute(query,value)
        row=my_cursor.fetchone()

        lblEmail =Label(showDataframe,text="Email :",font=("arial",12,"bold"))
        lblEmail =Label(showDataframe,text="Email :",font=("arial",12,"bold"))
        
        lblEmail.place(x=0,y=60)

        lbl3=Label(showDataframe,text=row,font=("arial",12,"bold"))
        lbl3.place(x=90,y=60)

        conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
        my_cursor = conn.cursor()
        query=("select Nationality from customer Where Mobile=%s")
        value=(self.var_contact.get(),)
        my_cursor.execute(query,value)
        row=my_cursor.fetchone()

        lblNationality =Label(showDataframe,text="Nationality :",font=("arial",12,"bold"))
        lblNationality =Label(showDataframe,text="Nationality:",font=("arial",12,"bold"))
        
        lblNationality.place(x=0,y=90)

        lbl4=Label(showDataframe,text=row,font=("arial",12,"bold"))
        lbl4.place(x=90,y=90)

        conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
        my_cursor = conn.cursor()
        query=("select Address from customer Where Mobile=%s")
        value=(self.var_contact.get(),)
        my_cursor.execute(query,value)
        row=my_cursor.fetchone()

        lblAddress =Label(showDataframe,text="Address:",font=("arial",12,"bold"))
        lblAddress =Label(showDataframe,text="Address :",font=("arial",12,"bold"))
        
        lblAddress.place(x=0,y=120)

        lbl5=Label(showDataframe,text=row,font=("arial",12,"bold"))
        lbl5.place(x=90,y=120)

    #search system==
    def search_data(self):
     conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
     my_cursor = conn.cursor()
     my_cursor.execute("SELECT * FROM room WHERE " + str(self.search_var.get()) + " LIKE '%" + str(self.txt_search.get()) + "%'")
     rows = my_cursor.fetchall()
     if len(rows) != 0:
        self.room_Table.delete(*self.room_Table.get_children())  # Fixed the variable name
        for i in rows:
            self.room_Table.insert("", END, values=i)
        conn.commit()
     conn.close()

    def total(self):
        try:
            inDate = self.var_checkin.get()
            outDate = self.var_checkout.get()

            # Convert to date objects
            inDate = datetime.strptime(inDate, "%d/%m/%Y")
            outDate = datetime.strptime(outDate, "%d/%m/%Y")

            # Calculate number of days
            no_of_days = abs((outDate - inDate).days)
            self.var_noofdays.set(no_of_days)

            # ====== Define rates ======
            meal_prices = {
                "Breakfast": 200,
                "Lunch": 350,
                "Dinner": 500
            }

            room_prices = {
                "Single": 800,
                "Double": 1200,
                "Luxury": 2000,
                "Duplex": 2500
            }

            # ====== Get selected values ======
            meal_price = meal_prices.get(self.var_meal.get(), 0)
            room_price = room_prices.get(self.var_roomtype.get(), 0)

            # ====== Calculate total ======
            base_cost = (meal_price + room_price) * no_of_days
            tax = base_cost * 0.09   # 9% tax
            total_cost = base_cost + tax

            # ====== Update the UI variables ======
            self.var_paidtax.set(f"Rs. {tax:.2f}")
            self.var_actualtotal.set(f"Rs. {base_cost:.2f}")
            self.var_total.set(f"Rs. {total_cost:.2f}")

        except ValueError:
            messagebox.showerror("Error", "Please enter valid dates in DD/MM/YYYY format", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Unexpected error: {str(e)}", parent=self.root)



            
            

if __name__ == "__main__":
    root = Tk()
    obj = Roombooking(root)
    root.mainloop()