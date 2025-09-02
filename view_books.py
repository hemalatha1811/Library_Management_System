from tkinter import *
from db import get_connection

def run():
    win = Toplevel()
    win.title("View Books")
    win.geometry("600x400")

    con = get_connection()
    cur = con.cursor()
    cur.execute("SELECT * FROM books")
    rows = cur.fetchall()
    con.close()

    for i, row in enumerate(rows):
        Label(win, text=str(row)).pack()