from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import random
import mysql.connector        

class Cust_Win:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Management System")
        self.root.geometry("1295x560+230+220")

        #========variables======
        self.var_ref = StringVar()
        x = random.randint(1000, 9999)
        self.var_ref.set(str(x))

        self.var_name = StringVar()
        self.var_Father = StringVar()
        self.var_gender = StringVar()
        self.var_postcode = StringVar()
        self.var_mobile = StringVar()
        self.var_email = StringVar()
        self.var_nationality = StringVar()
        self.var_address = StringVar()
        self.var_id_proof = StringVar()
        self.var_id_number = StringVar()

#======title==========
        lbl_title = Label(self.root, text="ADD CUSTOMER DETAILS", font=("times new roman", 18, "bold"), bg="black", fg="white", bd=4, relief=RIDGE)
        lbl_title.place(x=0, y=0, width=1295, height=50)

        #=========logo=========
        img2 = Image.open(r"D:\firstpythonapp\HMS\hotel.jpg")
        img2 = img2.resize((100, 46), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        lblimg = Label(self.root, image=self.photoimg2, bd=0, relief=RIDGE)
        lblimg.place(x=3, y=2, width=100, height=46)

        #=================labelframe===========
        labelframeleft = LabelFrame(self.root, bd=2, relief=RIDGE, text="Customer Details", padx=2, font=("times new roman", 14, "bold"))
        labelframeleft.place(x=5, y=50, width=425, height=490)

        #=========label and entries======
        # Customer Reference
        lbl_cust_ref = Label(labelframeleft, text="Customer Ref", font=("arial", 13, "bold"), padx=2, pady=6)
        lbl_cust_ref.grid(row=0, column=0, sticky=W)
        self.entry_ref = ttk.Entry(labelframeleft, textvariable=self.var_ref, font=("arial", 13, "bold"), width=29, state="readonly")
        self.entry_ref.grid(row=0, column=1)

        # Customer Name
        lbl_name = Label(labelframeleft, text="Customer Name", font=("arial", 13, "bold"), padx=2, pady=6)
        lbl_name.grid(row=1, column=0, sticky=W)
        self.entry_name = ttk.Entry(labelframeleft, textvariable=self.var_name, font=("arial", 13, "bold"), width=29)
        self.entry_name.grid(row=1, column=1)

        # Mother's Name
        lbl_Father = Label(labelframeleft, text="Father's Name", font=("arial", 13, "bold"), padx=2, pady=6)
        lbl_Father.grid(row=2, column=0, sticky=W)
        self.entry_Father = ttk.Entry(labelframeleft, textvariable=self.var_Father, font=("arial", 13, "bold"), width=29)
        self.entry_Father.grid(row=2, column=1)

        # Gender
        lbl_gender = Label(labelframeleft, text="Gender", font=("arial", 13, "bold"), padx=2, pady=6)
        lbl_gender.grid(row=3, column=0, sticky=W)
        self.combo_gender = ttk.Combobox(labelframeleft, textvariable=self.var_gender, font=("arial", 13, "bold"), width=27, state="readonly")
        self.combo_gender["values"] = ("Male", "Female", "Other")
        self.combo_gender.grid(row=3, column=1)

        # Postcode
        lbl_postcode = Label(labelframeleft, text="Postcode", font=("arial", 13, "bold"), padx=2, pady=6)
        lbl_postcode.grid(row=4, column=0, sticky=W)
        self.entry_postcode = ttk.Entry(labelframeleft, textvariable=self.var_postcode, font=("arial", 13, "bold"), width=29)
        self.entry_postcode.grid(row=4, column=1)

        # Mobile Number
        lbl_mobile = Label(labelframeleft, text="Mobile Number", font=("arial", 13, "bold"), padx=2, pady=6)
        lbl_mobile.grid(row=5, column=0, sticky=W)
        self.entry_mobile = ttk.Entry(labelframeleft, textvariable=self.var_mobile, font=("arial", 13, "bold"), width=29)
        self.entry_mobile.grid(row=5, column=1)
    

        # Email
        lbl_email = Label(labelframeleft, text="Email", font=("arial", 13, "bold"), padx=2, pady=6)
        lbl_email.grid(row=6, column=0, sticky=W)
        self.entry_email = ttk.Entry(labelframeleft, textvariable=self.var_email, font=("arial", 13, "bold"), width=29)
        self.entry_email.grid(row=6, column=1)

        # Nationality
        lbl_nationality = Label(labelframeleft, text="Nationality", font=("arial", 13, "bold"), padx=2, pady=6)
        lbl_nationality.grid(row=7, column=0, sticky=W)
        self.entry_nationality = ttk.Entry(labelframeleft, textvariable=self.var_nationality, font=("arial", 13, "bold"), width=29)
        self.entry_nationality.grid(row=7, column=1)

        # ID Proof Type
        lbl_id_proof = Label(labelframeleft, text="ID Proof Type", font=("arial", 13, "bold"), padx=2, pady=6)
        lbl_id_proof.grid(row=8, column=0, sticky=W)
        self.combo_id_proof = ttk.Combobox(labelframeleft, textvariable=self.var_id_proof, font=("arial", 13, "bold"), width=27, state="readonly")
        self.combo_id_proof["values"] = ("Aadhar Card", "Driving Licence", "Passport")
        self.combo_id_proof.grid(row=8, column=1)

        # ID Number
        lbl_id_number = Label(labelframeleft, text="ID Number", font=("arial", 13, "bold"), padx=2, pady=6)
        lbl_id_number.grid(row=9, column=0, sticky=W)
        self.entry_id_number = ttk.Entry(labelframeleft, textvariable=self.var_id_number, font=("arial", 13, "bold"), width=29)
        self.entry_id_number.grid(row=9, column=1)

        # Address
        lbl_address = Label(labelframeleft, text="Address", font=("arial", 13, "bold"), padx=2, pady=6)
        lbl_address.grid(row=10, column=0, sticky=W)
        self.entry_address = ttk.Entry(labelframeleft, textvariable=self.var_address, font=("arial", 13, "bold"), width=29)
        self.entry_address.grid(row=10, column=1)

        #================btns==========
        btn_frame = Frame(labelframeleft, bd=2, relief=RIDGE)
        btn_frame.place(x=0, y=400, width=412, height=40)

        btn_add = Button(btn_frame, text="Add", command=self.add_data, font=("arial", 12, "bold"), bg="black", fg="white", width=9)
        btn_add.grid(row=0, column=0, padx=1, pady=2)

        btn_update = Button(btn_frame, text="Update", command=self.update_data, font=("arial", 12, "bold"), bg="black", fg="white", width=9)
        btn_update.grid(row=0, column=1, padx=1, pady=2)

        btn_delete = Button(btn_frame, text="Delete", command=self.delete_data, font=("arial", 12, "bold"), bg="black", fg="white", width=9)
        btn_delete.grid(row=0, column=2, padx=1, pady=2)

        btn_reset = Button(btn_frame, text="Reset", command=self.reset_data, font=("arial", 12, "bold"), bg="black", fg="white", width=9)
        btn_reset.grid(row=0, column=3, padx=1, pady=2)

        #============table frame============
        Table_Frame = LabelFrame(self.root, bd=2, relief=RIDGE, text="View Details and Search System", font=("arial", 12, "bold"), padx=2)
        Table_Frame.place(x=435, y=50, width=860, height=490)

        lbl_search_by = Label(Table_Frame, text="Search By:", font=("arial", 13, "bold"), bg="red", fg="white")
        lbl_search_by.grid(row=0, column=0, sticky=W, padx=2)

        self.search_var = StringVar()
        combo_search = ttk.Combobox(Table_Frame, textvariable=self.search_var, font=("arial", 13, "bold"), width=24, state="readonly")
        combo_search["values"] = ("Mobile", "Ref")
        combo_search.grid(row=0, column=1, padx=2)

        self.txt_search = StringVar()
        txt_search = ttk.Entry(Table_Frame, textvariable=self.txt_search, font=("arial", 13, "bold"), width=24)
        txt_search.grid(row=0, column=2, padx=2)

        btn_search = Button(Table_Frame, text="Search", command=self.search_data, font=("arial", 12, "bold"), bg="black", fg="white", width=9)
        btn_search.grid(row=0, column=3, padx=2)

        btn_show_all = Button(Table_Frame, text="Show All", command=self.fetch_data, font=("arial", 12, "bold"), bg="black", fg="white", width=9)
        btn_show_all.grid(row=0, column=4, padx=2)

        #===========show data table==================
        detail_table = Frame(Table_Frame, bd=2, relief=RIDGE)
        detail_table.place(x=0, y=50, width=850, height=415)

        scroll_x = ttk.Scrollbar(detail_table, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(detail_table, orient=VERTICAL)

        self.Cust_Details_Table = ttk.Treeview(detail_table, column=("ref", "name", "father", "gender", "post", "mobile", "email", "nationality", "idproof", "idnumber", "address"), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        
        scroll_x.config(command=self.Cust_Details_Table.xview)
        scroll_y.config(command=self.Cust_Details_Table.yview)
        
        self.Cust_Details_Table.heading("ref", text="Refer No")
        self.Cust_Details_Table.heading("name", text="Name")
        self.Cust_Details_Table.heading("father", text="Father Name")
        self.Cust_Details_Table.heading("gender", text="Gender")
        self.Cust_Details_Table.heading("post", text="Postcode")
        self.Cust_Details_Table.heading("mobile", text="Mobile")
        self.Cust_Details_Table.heading("email", text="Email")
        self.Cust_Details_Table.heading("nationality", text="Nationality")
        self.Cust_Details_Table.heading("idproof", text="ID Proof")
        self.Cust_Details_Table.heading("idnumber", text="ID Number")
        self.Cust_Details_Table.heading("address", text="Address")
        
        self.Cust_Details_Table["show"] = "headings"
        
        self.Cust_Details_Table.column("ref", width=100)
        self.Cust_Details_Table.column("name", width=100)
        self.Cust_Details_Table.column("father", width=100)
        self.Cust_Details_Table.column("gender", width=100)
        self.Cust_Details_Table.column("post", width=100)
        self.Cust_Details_Table.column("mobile", width=100)
        self.Cust_Details_Table.column("email", width=100)
        self.Cust_Details_Table.column("nationality", width=100)
        self.Cust_Details_Table.column("idproof", width=100)
        self.Cust_Details_Table.column("idnumber", width=100)
        self.Cust_Details_Table.column("address", width=100)
        
        self.Cust_Details_Table.pack(fill=BOTH, expand=1)
        self.Cust_Details_Table.bind("<ButtonRelease-1>", self.get_cursor)
        self.fetch_data()

    def add_data(self):
     if self.var_mobile.get() == "" or self.var_Father.get() == "":
        messagebox.showerror("Error", "All fields are required", parent=self.root)
     else:
        try:
            conn = mysql.connector.connect(
                host="localhost", 
                username="root", 
                password="W7301@jqir", 
                database="hms"
            )
            my_cursor = conn.cursor()
            my_cursor.execute("""
                INSERT INTO customer (
                    Ref, Name, Father, Gender, PostCode, Mobile, Email, Nationality, IdProof, IdNumber, Address
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                self.var_ref.get(),
                self.var_name.get(),
                self.var_Father.get(),
                self.var_gender.get(),
                self.var_postcode.get(),
                self.var_mobile.get(),
                self.var_email.get(),
                self.var_nationality.get(),
                self.var_id_proof.get(),
                self.var_id_number.get(),
                self.var_address.get()
            ))
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Success", "Customer has been added", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Something went wrong: {str(e)}", parent=self.root)


    def fetch_data(self):
        conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
        my_cursor = conn.cursor()
        my_cursor.execute("select * from customer")
        rows = my_cursor.fetchall()
        if len(rows) != 0:
            self.Cust_Details_Table.delete(*self.Cust_Details_Table.get_children())
            for i in rows:
                self.Cust_Details_Table.insert("", END, values=i)
            conn.commit()
        conn.close()

    def get_cursor(self, event=""):
        cursor_row = self.Cust_Details_Table.focus()
        content = self.Cust_Details_Table.item(cursor_row)
        row = content["values"]
        self.var_ref.set(row[0])
        self.var_name.set(row[1])
        self.var_Father.set(row[2])
        self.var_gender.set(row[3])
        self.var_postcode.set(row[4])
        self.var_mobile.set(row[5])
        self.var_email.set(row[6])
        self.var_nationality.set(row[7])
        self.var_id_proof.set(row[8])
        self.var_id_number.set(row[9])
        self.var_address.set(row[10])

    def update_data(self):
        if self.var_mobile.get() == "":
            messagebox.showerror("Error", "Please enter mobile number", parent=self.root)
        else:
            conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir",database="hms")
            my_cursor = conn.cursor()
            my_cursor.execute("update customer set Name=%s, Father=%s, Gender=%s, PostCode=%s, Mobile=%s, Email=%s, Nationality=%s, Idproof=%s, Idnumber=%s, Address=%s where Ref=%s", (
                self.var_name.get(),
                self.var_Father.get(),
                self.var_gender.get(),
                self.var_postcode.get(),
                self.var_mobile.get(),
                self.var_email.get(),
                self.var_nationality.get(),
                self.var_id_proof.get(),
                self.var_id_number.get(),
                self.var_address.get(),
                self.var_ref.get()
            ))
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Update", "Customer details have been updated successfully", parent=self.root)

    def delete_data(self):
        m_delete = messagebox.askyesno("Hotel Management System", "Do you want to delete this customer?", parent=self.root)
        if m_delete > 0:
            conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir", database="hms")
            my_cursor = conn.cursor()
            query = "delete from customer where Ref=%s"
            value = (self.var_ref.get(),)
            my_cursor.execute(query, value)
            conn.commit()
            self.fetch_data()
            conn.close()
        else:
            if not m_delete:
                return

    def reset_data(self):
        x = random.randint(1000, 9999)
        self.var_ref.set(str(x))
        self.var_name.set("")
        self.var_Father.set("")
        self.var_gender.set("")
        self.var_postcode.set("")
        self.var_mobile.set("")
        self.var_email.set("")
        self.var_nationality.set("")
        self.var_id_proof.set("")
        self.var_id_number.set("")
        self.var_address.set("")

    def search_data(self):
        conn = mysql.connector.connect(host="localhost", username="root", password="W7301@jqir",database="hms")
        my_cursor = conn.cursor()
        my_cursor.execute("select * from customer where " + str(self.search_var.get()) + " LIKE '%" + str(self.txt_search.get()) + "%'")
        rows = my_cursor.fetchall()
        if len(rows) != 0:
            self.Cust_Details_Table.delete(*self.Cust_Details_Table.get_children())
            for i in rows:
                self.Cust_Details_Table.insert("", END, values=i)
            conn.commit()
        conn.close()

if __name__ == "__main__":
    root = Tk()
    obj = Cust_Win(root)
    root.mainloop()
