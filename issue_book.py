from tkinter import *
from db import get_connection
from tkinter import messagebox
import datetime

def run():
    win = Toplevel()
    win.title("Issue Book")
    win.geometry("300x300")

    Label(win, text="Book ID").pack()
    book_id = Entry(win)
    book_id.pack()

    Label(win, text="Student Name").pack()
    student = Entry(win)
    student.pack()

    def issue():
        con = get_connection()
        cur = con.cursor()
        cur.execute("INSERT INTO issued_books (book_id, student_name, issue_date) VALUES (%s, %s, %s)",
                    (book_id.get(), student.get(), datetime.date.today()))
        con.commit()
        con.close()
        messagebox.showinfo("Success", "Book issued!")

    Button(win, text="Issue", command=issue).pack(pady=10)