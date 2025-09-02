from tkinter import *
from db import get_connection
from tkinter import messagebox

def run():
    win = Toplevel()
    win.title("Add Book")
    win.geometry("300x300")

    Label(win, text="Title").pack()
    title = Entry(win)
    title.pack()

    Label(win, text="Author").pack()
    author = Entry(win)
    author.pack()

    Label(win, text="Genre").pack()
    genre = Entry(win)
    genre.pack()

    Label(win, text="Quantity").pack()
    qty = Entry(win)
    qty.pack()

    def add():
        con = get_connection()
        cur = con.cursor()
        cur.execute("INSERT INTO books (title, author, genre, quantity) VALUES (%s, %s, %s, %s)",
                    (title.get(), author.get(), genre.get(), qty.get()))
        con.commit()
        con.close()
        messagebox.showinfo("Success", "Book added successfully!")

    Button(win, text="Add Book", command=add).pack(pady=10)

