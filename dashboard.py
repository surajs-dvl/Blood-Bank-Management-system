import customtkinter as ctk
import sqlite3
from tkinter import ttk, messagebox
from datetime import datetime

class Dashboard(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Blood Bank Management System")
        self.geometry("1200x800")
        self.configure(fg_color="#EBEBEB")

        # Layout Configuration
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # ================= TOP HEADER =================
        self.header = ctk.CTkFrame(self, height=60, fg_color="#CD4646", corner_radius=0)
        self.header.grid(row=0, column=0, columnspan=2, sticky="ew")
        self.header.pack_propagate(False) 

        ctk.CTkLabel(self.header, text="🩸 Blood Bank Management System", 
                     text_color="white", font=("Arial", 20, "bold")).pack(side="left", padx=30)
        
        ctk.CTkLabel(self.header, text="Administrator ▾", 
                     text_color="white", font=("Arial", 14)).pack(side="right", padx=30)

        # ================= SIDEBAR =================
        self.sidebar = ctk.CTkFrame(self, width=240, fg_color="#D56A6A", corner_radius=0)
        self.sidebar.grid(row=1, column=0, sticky="ns")
        self.sidebar.grid_propagate(False)

        buttons = [
            ("🏠 Home", self.show_home),
            ("👥 Donors", self.show_donors),
            ("🩸 Blood Donations", self.show_blood_donations),
            ("📋 Requests", self.show_requests),
            ("🏥 Handed Over", self.show_handed_over),
            ("⚙️ Users", self.show_users)
        ]

        for text, cmd in buttons:
            btn = ctk.CTkButton(self.sidebar, text=text, command=cmd,
                                fg_color="transparent", text_color="white", 
                                font=("Arial", 16), anchor="w", hover_color="#8B1E1E", height=45)
            btn.pack(fill="x", pady=5, padx=15)

        # ================= MAIN CONTENT AREA =================
        self.main_frame = ctk.CTkFrame(self, fg_color="#EBEBEB", corner_radius=0)
        self.main_frame.grid(row=1, column=1, sticky="nsew", padx=20, pady=20)

        self.show_home()

    def clear_main_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    # ================= HOME DASHBOARD (DYNAMIC) =================
    def show_home(self):
        self.clear_main_frame()
        
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM donors")
        total_donors = cursor.fetchone()[0]
        
        today_date = datetime.now().strftime('%Y-%m-%d')
        cursor.execute("SELECT COUNT(*) FROM requests WHERE date = ?", (today_date,))
        today_reqs = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM requests WHERE status = 'Approved' AND date = ?", (today_date,))
        today_approved = cursor.fetchone()[0]

        cursor.execute("SELECT blood_group, liters FROM blood_stock")
        stock_data = dict(cursor.fetchall())
        conn.close()

        content_box = ctk.CTkScrollableFrame(self.main_frame, fg_color="white", corner_radius=10)
        content_box.pack(fill="both", expand=True)

        ctk.CTkLabel(content_box, text="Welcome back Administrator!", 
                     font=("Arial", 14), text_color="gray").pack(anchor="w", padx=25, pady=(20, 5))
        
        ctk.CTkLabel(content_box, text="Available Blood per group in Liters", 
                     font=("Arial", 22, "bold"), text_color="#333333").pack(anchor="w", padx=25, pady=(0, 20))

        blood_grid = ctk.CTkFrame(content_box, fg_color="transparent")
        blood_grid.pack(fill="x", padx=20)
        for i in range(4): blood_grid.grid_columnconfigure(i, weight=1)

        groups = ['A+', 'B+', 'O+', 'AB+', 'A-', 'B-', 'O-', 'AB-']
        r, c = 0, 0
        for g in groups:
            amount = round(stock_data.get(g, 0.0), 2)
            card = self.create_blood_card(blood_grid, g, amount)
            card.grid(row=r, column=c, padx=10, pady=10, sticky="ew")
            c += 1
            if c > 3: c = 0; r += 1

        stats_grid = ctk.CTkFrame(content_box, fg_color="transparent")
        stats_grid.pack(fill="x", padx=20, pady=40)
        for i in range(4): stats_grid.grid_columnconfigure(i, weight=1)

        self.create_stat_card(stats_grid, str(total_donors), "Total Donors", "👥", "#3498db").grid(row=0, column=0, padx=10, sticky="ew")
        self.create_stat_card(stats_grid, str(today_reqs), "Today's Requests", "📋", "#e74c3c").grid(row=0, column=1, padx=10, sticky="ew")
        self.create_stat_card(stats_grid, str(today_approved), "Today's Approved", "✔️", "#2ecc71").grid(row=0, column=2, padx=10, sticky="ew")
        self.create_stat_card(stats_grid, "Live", "System Status", "📡", "#2c3e50").grid(row=0, column=3, padx=10, sticky="ew")

    def create_blood_card(self, parent, group, amount):
        card = ctk.CTkFrame(parent, fg_color="#F8F9FA", corner_radius=12, border_width=1, border_color="#E0E0E0", height=90)
        card.grid_propagate(False)
        ctk.CTkLabel(card, text=f"{amount} L", font=("Arial", 18, "bold"), text_color="#CD4646").place(relx=0.1, rely=0.5, anchor="w")
        ctk.CTkLabel(card, text=group, font=("Arial", 28, "bold")).place(relx=0.6, rely=0.5, anchor="e")
        ctk.CTkLabel(card, text="🩸", font=("Arial", 32)).place(relx=0.85, rely=0.5, anchor="e")
        return card

    def create_stat_card(self, parent, number, title, icon, color):
        card = ctk.CTkFrame(parent, fg_color="#F8F9FA", corner_radius=12, border_width=1, border_color="#E0E0E0", height=110)
        card.grid_propagate(False)
        ctk.CTkLabel(card, text=number, font=("Arial", 26, "bold"), text_color=color).place(relx=0.1, rely=0.35, anchor="w")
        ctk.CTkLabel(card, text=title, font=("Arial", 13), text_color="gray").place(relx=0.1, rely=0.7, anchor="w")
        ctk.CTkLabel(card, text=icon, font=("Arial", 40), text_color=color).place(relx=0.85, rely=0.5, anchor="e")
        return card

    # ================= DONOR MANAGEMENT =================
    def show_donors(self):
        self.clear_main_frame()
        ctk.CTkLabel(self.main_frame, text="Donor Management", font=("Arial", 24, "bold")).pack(pady=10, anchor="w", padx=10)

        form_frame = ctk.CTkFrame(self.main_frame, fg_color="white", corner_radius=10)
        form_frame.pack(fill="x", padx=10, pady=10)

        inputs = {}
        fields = [("Name", 0), ("Age", 1), ("Gender", 2), ("Phone", 4)]
        for label, col in fields:
            entry = ctk.CTkEntry(form_frame, placeholder_text=label, width=140)
            entry.grid(row=0, column=col, padx=10, pady=20)
            inputs[label] = entry
        
        bg_menu = ctk.CTkOptionMenu(form_frame, values=['A+', 'B+', 'O+', 'AB+', 'A-', 'B-', 'O-', 'AB-'], width=100)
        bg_menu.grid(row=0, column=3, padx=10)

        table_frame = ctk.CTkFrame(self.main_frame)
        table_frame.pack(padx=20, pady=10, fill="both", expand=True) 

        columns = ("ID", "Name", "Age", "Gender", "Blood", "Phone")
        style = ttk.Style()
        style.configure("Treeview", rowheight=40) 

        tree = ttk.Treeview(table_frame, columns=columns, show="headings")
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, anchor="center", width=100) 
        tree.pack(fill="both", expand=True, padx=5, pady=5)

        def load_data():
            tree.delete(*tree.get_children())
            conn = sqlite3.connect("database.db")
            for row in conn.execute("SELECT * FROM donors"): tree.insert("", "end", values=row)
            conn.close()

        def add_donor():
            conn = sqlite3.connect("database.db")
            conn.execute("INSERT INTO donors (name, age, gender, blood_group, phone) VALUES (?,?,?,?,?)",
                         (inputs["Name"].get(), inputs["Age"].get(), inputs["Gender"].get(), bg_menu.get(), inputs["Phone"].get()))
            conn.commit()
            conn.close()
            load_data()

        ctk.CTkButton(form_frame, text="Add Donor", fg_color="#CD4646", command=add_donor).grid(row=0, column=5, padx=10)
        load_data()

    # ================= BLOOD DONATIONS =================
    def show_blood_donations(self):
        self.clear_main_frame()
        ctk.CTkLabel(self.main_frame, text="Log Blood Donation", font=("Arial", 24, "bold")).pack(pady=20, padx=20, anchor="w")
        
        container = ctk.CTkFrame(self.main_frame, fg_color="white", corner_radius=10)
        container.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(container, text="Select Blood Group:").grid(row=0, column=0, padx=20, pady=30)
        bg_var = ctk.StringVar(value="O+")
        ctk.CTkOptionMenu(container, variable=bg_var, values=['A+', 'B+', 'O+', 'AB+', 'A-', 'B-', 'O-', 'AB-']).grid(row=0, column=1)

        ctk.CTkLabel(container, text="Amount (Liters):").grid(row=0, column=2, padx=20)
        amt_entry = ctk.CTkEntry(container, placeholder_text="0.5")
        amt_entry.grid(row=0, column=3)

        def save_donation():
            conn = sqlite3.connect("database.db")
            conn.execute("UPDATE blood_stock SET liters = liters + ? WHERE blood_group = ?", (float(amt_entry.get()), bg_var.get()))
            conn.commit()
            conn.close()
            amt_entry.delete(0, 'end')
            messagebox.showinfo("Success", "Blood Donation Recorded!")
            self.show_home() 

        ctk.CTkButton(container, text="Confirm Donation", fg_color="#CD4646", command=save_donation).grid(row=0, column=4, padx=20)

    # ================= REQUESTS (FIXED PERSISTENCE & APPROVE) =================
    def show_requests(self):
        self.clear_main_frame()
        ctk.CTkLabel(self.main_frame, text="Blood Requests", font=("Arial", 24, "bold")).pack(pady=10, padx=10, anchor="w")
        
        f = ctk.CTkFrame(self.main_frame, fg_color="white")
        f.pack(fill="x", padx=10, pady=5)
        p_name = ctk.CTkEntry(f, placeholder_text="Patient Name"); p_name.pack(side="left", padx=10, pady=10)
        p_bg = ctk.CTkOptionMenu(f, values=['A+', 'B+', 'O+', 'AB+', 'A-', 'B-', 'O-', 'AB-']); p_bg.pack(side="left", padx=10)
        p_amt = ctk.CTkEntry(f, placeholder_text="Liters"); p_amt.pack(side="left", padx=10)

        # Table for Pending Requests
        t_cont = ctk.CTkFrame(self.main_frame, fg_color="white")
        t_cont.pack(fill="both", expand=True, padx=10, pady=10)
        
        tree = ttk.Treeview(t_cont, columns=("ID", "Patient", "Group", "Liters", "Status", "Date"), show="headings")
        for c in ("ID", "Patient", "Group", "Liters", "Status", "Date"): 
            tree.heading(c, text=c)
            tree.column(c, width=100, anchor="center")
        tree.pack(fill="both", expand=True, padx=10, pady=10)

        def load_requests():
            tree.delete(*tree.get_children())
            conn = sqlite3.connect("database.db")
            for row in conn.execute("SELECT * FROM requests WHERE status='Pending'"): 
                tree.insert("", "end", values=row)
            conn.close()

        def add_req():
            if not p_name.get() or not p_amt.get():
                messagebox.showerror("Error", "Please fill all fields")
                return
            conn = sqlite3.connect("database.db")
            conn.execute("INSERT INTO requests (patient_name, blood_group, liters, status, date) VALUES (?,?,?,?,?)",
                         (p_name.get(), p_bg.get(), float(p_amt.get()), 'Pending', datetime.now().strftime('%Y-%m-%d')))
            conn.commit()
            conn.close()
            p_name.delete(0, 'end')
            p_amt.delete(0, 'end')
            load_requests()

        def approve_request():
            selected_item = tree.selection()
            if not selected_item:
                messagebox.showwarning("Selection Error", "Please select a request to approve.")
                return
            
            req_data = tree.item(selected_item)['values']
            req_id, b_group, amount = req_data[0], req_data[2], float(req_data[3])

            conn = sqlite3.connect("database.db")
            cursor = conn.cursor()
            
            # Check if stock exists
            cursor.execute("SELECT liters FROM blood_stock WHERE blood_group=?", (b_group,))
            stock = cursor.fetchone()
            
            if stock and stock[0] >= amount:
                # Deduct from stock and update request
                cursor.execute("UPDATE blood_stock SET liters = liters - ? WHERE blood_group=?", (amount, b_group))
                cursor.execute("UPDATE requests SET status='Approved' WHERE id=?", (req_id,))
                conn.commit()
                messagebox.showinfo("Success", f"Request approved. {amount}L deducted from {b_group} stock.")
                load_requests()
            else:
                messagebox.showerror("Stock Error", f"Insufficient {b_group} blood in stock!")
            
            conn.close()

        ctk.CTkButton(f, text="Submit Request", fg_color="#CD4646", command=add_req).pack(side="left", padx=10)
        ctk.CTkButton(self.main_frame, text="✅ Approve Selected Request", fg_color="#2ecc71", command=approve_request).pack(pady=10)
        
        load_requests()

    def show_handed_over(self):
        self.clear_main_frame()
        ctk.CTkLabel(self.main_frame, text="Handed Over (Completed)", font=("Arial", 24, "bold")).pack(pady=20, padx=20, anchor="w")
        t_cont = ctk.CTkFrame(self.main_frame, fg_color="white")
        t_cont.pack(fill="both", expand=True, padx=20, pady=10)
        
        tree = ttk.Treeview(t_cont, columns=("ID", "Patient", "Group", "Liters", "Date"), show="headings")
        for c in ("ID", "Patient", "Group", "Liters", "Date"): 
            tree.heading(c, text=c)
            tree.column(c, anchor="center")
        tree.pack(fill="both", expand=True, padx=10, pady=10)

        conn = sqlite3.connect("database.db")
        for row in conn.execute("SELECT id, patient_name, blood_group, liters, date FROM requests WHERE status='Approved'"):
            tree.insert("", "end", values=row)
        conn.close()

    def show_users(self):
        self.clear_main_frame()
        ctk.CTkLabel(self.main_frame, text="System Users", font=("Arial", 24, "bold")).pack(pady=20, padx=20, anchor="w")
        t_cont = ctk.CTkFrame(self.main_frame, fg_color="white")
        t_cont.pack(fill="both", expand=True, padx=20, pady=10)
        tree = ttk.Treeview(t_cont, columns=("ID", "Username"), show="headings")
        tree.heading("ID", text="ID"); tree.heading("Username", text="Username")
        tree.pack(fill="both", expand=True, padx=10, pady=10)
        conn = sqlite3.connect("database.db")
        for row in conn.execute("SELECT id, username FROM users"): tree.insert("", "end", values=row)
        conn.close()
