from tkinter import *
from tkinter import ttk, messagebox
import mysql.connector
from PIL import Image, ImageTk
from datetime import datetime

class HotelReport:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Management System - Monthly Report")
        self.root.geometry("1295x650+230+220")

        # ====== Title ====== 
        lbl_title = Label(
            self.root,
            text="HOTEL MONTHLY REPORT",
            font=("times new roman", 20, "bold"),
            bg="black",
            fg="white",
            bd=4,
            relief=RIDGE
        )
        lbl_title.place(x=0, y=0, width=1295, height=50)

        # ====== Logo ====== 
        try:
            img2 = Image.open("hotel.jpg")  # adjust path if needed
            img2 = img2.resize((100, 46))
            self.photoimg2 = ImageTk.PhotoImage(img2)
            lblimg = Label(self.root, image=self.photoimg2, bd=0, relief=RIDGE)
            lblimg.place(x=3, y=2, width=100, height=46)
        except Exception:
            pass

        # ====== Filter Frame (Month & Year selection) ======
        filter_frame = LabelFrame(self.root, text="Filter Report", font=("times new roman", 14, "bold"), bd=4, relief=RIDGE)
        filter_frame.place(x=10, y=60, width=1270, height=80)

        lbl_year = Label(filter_frame, text="Select Year:", font=("arial", 13, "bold"))
        lbl_year.grid(row=0, column=0, padx=10, pady=5, sticky=W)

        self.var_year = StringVar()
        year_combo = ttk.Combobox(filter_frame, textvariable=self.var_year, font=("arial", 12, "bold"), width=15, state="readonly")
        year_combo["values"] = [str(y) for y in range(2020, datetime.now().year + 1)]
        year_combo.current(len(year_combo["values"]) - 1)
        year_combo.grid(row=0, column=1, padx=10, pady=5)

        lbl_month = Label(filter_frame, text="Select Month:", font=("arial", 13, "bold"))
        lbl_month.grid(row=0, column=2, padx=10, pady=5, sticky=W)

        self.var_month = StringVar()
        month_combo = ttk.Combobox(filter_frame, textvariable=self.var_month, font=("arial", 12, "bold"), width=15, state="readonly")
        month_combo["values"] = (
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December"
        )
        month_combo.current(datetime.now().month - 1)
        month_combo.grid(row=0, column=3, padx=10, pady=5)

        btn_filter = Button(filter_frame, text="Show Report", command=self.fetch_report_data, font=("arial", 12, "bold"), bg="black", fg="white", width=15)
        btn_filter.grid(row=0, column=4, padx=10)

        # ====== Table Frame ======
        table_frame = Frame(self.root, bd=2, relief=RIDGE)
        table_frame.place(x=10, y=150, width=1270, height=420)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.report_table = ttk.Treeview(
            table_frame,
            columns=("ref", "name", "roomno", "roomtype", "checkin", "checkout", "total"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.report_table.xview)
        scroll_y.config(command=self.report_table.yview)

        self.report_table.heading("ref", text="Ref No")
        self.report_table.heading("name", text="Customer Name")
        self.report_table.heading("roomno", text="Room No")
        self.report_table.heading("roomtype", text="Room Type")
        self.report_table.heading("checkin", text="Check-in")
        self.report_table.heading("checkout", text="Check-out")
        self.report_table.heading("total", text="Total Amount")

        self.report_table["show"] = "headings"
        for col in ("ref", "name", "roomno", "roomtype", "checkin", "checkout", "total"):
            self.report_table.column(col, width=150)
        self.report_table.pack(fill=BOTH, expand=1)

        # ====== Earnings Label ======
        self.lbl_earning = Label(self.root, text="Total Monthly Earnings: Rs. 0.00", font=("times new roman", 16, "bold"), bg="black", fg="gold")
        self.lbl_earning.place(x=10, y=580, width=1270, height=40)

    # ====== Fetch Data ======
    def fetch_report_data(self):
        year = self.var_year.get()
        month = self.var_month.get()

        if not year or not month:
            messagebox.showerror("Error", "Please select both Year and Month", parent=self.root)
            return

        month_number = datetime.strptime(month, "%B").month
        try:
            conn = mysql.connector.connect(
                host="localhost",
                username="root",
                password="W7301@jqir",  # change your password
                database="hms"
            )
            my_cursor = conn.cursor()

            # Assuming check_in is stored in DD/MM/YYYY format
            query = """
                SELECT c.Ref, c.Name, r.room, r.roomtype, r.check_in, r.check_out, r.noOfdays
                FROM customer c
                INNER JOIN room r ON c.Mobile = r.Contact
            """
            my_cursor.execute(query)
            rows = my_cursor.fetchall()
            self.report_table.delete(*self.report_table.get_children())

            total_earning = 0.0
            for row in rows:
                try:
                    checkin_date = datetime.strptime(row[4], "%d/%m/%Y")
                    if checkin_date.year == int(year) and checkin_date.month == month_number:
                        days = float(row[6]) if row[6] else 0
                        total = days * 1000  # you can adjust rate per day
                        total_earning += total
                        self.report_table.insert("", END, values=(row[0], row[1], row[2], row[3], row[4], row[5], f"Rs. {total:.2f}"))
                except Exception:
                    continue

            self.lbl_earning.config(text=f"Total Monthly Earnings: Rs. {total_earning:.2f}")
            conn.close()

        except Exception as e:
            messagebox.showerror("Error", f"Error fetching data: {str(e)}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = HotelReport(root)
    root.mainloop()
