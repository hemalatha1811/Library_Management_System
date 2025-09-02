from tkinter import *
from tkinter import messagebox
import mysql.connector
from db import get_connection

class LoginWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Login")
        self.root.geometry("400x300")

        Label(root, text="Username").pack(pady=10)
        self.username = Entry(root)
        self.username.pack()

        Label(root, text="Password").pack(pady=10)
        self.password = Entry(root, show='*')
        self.password.pack()

        Button(root, text="Login", command=self.login).pack(pady=20)

    def login(self):
        user = self.username.get()
        pwd = self.password.get()

        con = get_connection() #mysql.connector.connect(host="localhost", user="root", password="admin123", database="library_db")
        cur = con.cursor()
        cur.execute("SELECT * FROM users WHERE username=%s AND password=%s", (user, pwd))
        result = cur.fetchone()
        con.close()

        if result:
            messagebox.showinfo("Success", "Login successful")
            self.root.destroy()
            import dashboard
            dashboard.main_dashboard()
        else:
            messagebox.showerror("Error", "Invalid credentials")
