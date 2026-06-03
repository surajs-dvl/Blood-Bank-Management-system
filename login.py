import customtkinter as ctk
from tkinter import messagebox
import sqlite3
from dashboard import Dashboard

class LoginApp(ctk.CTk):

    def __init__(self):
        super().__init__()
        self.title("Login")
        self.geometry("400x300")

        ctk.CTkLabel(self, text="Login", font=("Arial", 20)).pack(pady=20)

        self.username = ctk.CTkEntry(self, placeholder_text="Username")
        self.username.pack(pady=10)

        self.password = ctk.CTkEntry(self, placeholder_text="Password", show="*")
        self.password.pack(pady=10)

        ctk.CTkButton(self, text="Login", command=self.login).pack(pady=10)
        ctk.CTkButton(self, text="Register", command=self.open_register).pack()

    def login(self):
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users WHERE username=? AND password=?",
                       (self.username.get(), self.password.get()))

        if cursor.fetchone():
            self.destroy()
            Dashboard().mainloop()
        else:
            messagebox.showerror("Error", "Invalid Credentials")

        conn.close()

    def open_register(self):
        RegisterWindow()


class RegisterWindow(ctk.CTkToplevel):

    def __init__(self):
        super().__init__()
        self.title("Register")
        self.geometry("300x250")

        self.username = ctk.CTkEntry(self, placeholder_text="Username")
        self.username.pack(pady=10)

        self.password = ctk.CTkEntry(self, placeholder_text="Password", show="*")
        self.password.pack(pady=10)

        ctk.CTkButton(self, text="Create Account", command=self.register).pack(pady=10)

    def register(self):
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        try:
            cursor.execute("INSERT INTO users(username, password) VALUES (?, ?)",
                           (self.username.get(), self.password.get()))
            conn.commit()
            messagebox.showinfo("Success", "Account Created")
            self.destroy()
        except:
            messagebox.showerror("Error", "Username exists")

        conn.close()
