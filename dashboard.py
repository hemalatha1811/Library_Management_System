from tkinter import *
import add_book, view_books, issue_book, return_book, delete_book

def main_dashboard():
    root = Tk()
    root.title("Library Dashboard")
    root.geometry("400x400")

    Button(root, text="Add Book", command=add_book.run).pack(pady=10)
    Button(root, text="View Books", command=view_books.run).pack(pady=10)
    Button(root, text="Issue Book", command=issue_book.run).pack(pady=10)
    Button(root, text="Return Book", command=return_book.run).pack(pady=10)
    Button(root, text="Delete Book", command=delete_book.run).pack(pady=10)

    root.mainloop()