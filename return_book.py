from tkinter import *
from db import get_connection
from tkinter import messagebox
import datetime

def run():
    win = Toplevel()
    win.title("Return Book")
    win.geometry("300x300")

    Label(win, text="Issue ID").pack()
    issue_id = Entry(win)
    issue_id.pack()

    def return_bk():
        con = get_connection()
        cur = con.cursor()
        cur.execute("UPDATE issued_books SET return_date=%s WHERE issue_id=%s",
                    (datetime.date.today(), issue_id.get()))
        con.commit()
        con.close()
        messagebox.showinfo("Success", "Book returned!")

    Button(win, text="Return", command=return_bk).pack(pady=10)