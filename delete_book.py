from tkinter import *
from db import get_connection
from tkinter import messagebox

def run():
    win = Toplevel()
    win.title("Delete Book")
    win.geometry("300x200")

    Label(win, text="Book ID to Delete").pack()
    book_id = Entry(win)
    book_id.pack()

    def delete():
        con = get_connection()
        cur = con.cursor()
        cur.execute("DELETE FROM issued_books WHERE book_id=%s", (book_id.get(),))
        con.commit()
        con.close()
        messagebox.showinfo("Deleted", "Book deleted successfully!")

    Button(win, text="Delete", command=delete).pack(pady=10)
