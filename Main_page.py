import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import sqlite3

from member_page import MemberPage
from report_page import ReportPage
from login_page import LoginPage

class MainPage(tk.Frame):
    def __init__(self, master, controller):
        super().__init__(master)
        self.controller = controller
        self.configure(bg="#ecf0f1")

        nav = tk.Frame(self, bg="#dff9fb")
        nav.pack(fill="x", padx=10, pady=5)
        tk.Button(nav, text="👥 Members", command=lambda: controller.show_frame(MemberPage)).pack(side="left", padx=5)
        tk.Button(nav, text="📊 Reports", command=lambda: controller.show_frame(ReportPage)).pack(side="left", padx=5)
        tk.Button(nav, text="🔐 Logout", command=lambda: controller.show_frame(LoginPage)).pack(side="right", padx=5)

        tk.Label(self, text="📚 Book Management", font=("Segoe UI", 16, "bold"), bg="#ecf0f1").pack(pady=10)

        self.title_var = tk.StringVar()
        self.author_var = tk.StringVar()
        self.year_var = tk.StringVar()
        self.isbn_var = tk.StringVar()

        form = tk.Frame(self, bg="#ecf0f1")
        form.pack(pady=10)
        tk.Label(form, text="Title", bg="#ecf0f1").grid(row=0, column=0)
        tk.Entry(form, textvariable=self.title_var).grid(row=0, column=1, padx=10)
        tk.Label(form, text="Author", bg="#ecf0f1").grid(row=0, column=2)
        tk.Entry(form, textvariable=self.author_var).grid(row=0, column=3, padx=10)
        tk.Label(form, text="Year", bg="#ecf0f1").grid(row=1, column=0)
        tk.Entry(form, textvariable=self.year_var).grid(row=1, column=1, padx=10)
        tk.Label(form, text="ISBN", bg="#ecf0f1").grid(row=1, column=2)
        tk.Entry(form, textvariable=self.isbn_var).grid(row=1, column=3, padx=10)

        btn_frame = tk.Frame(self, bg="#ecf0f1")
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="Add Book", command=self.add_book, bg="#27ae60", fg="white").pack(side="left", padx=10)
        tk.Button(btn_frame, text="Refresh", command=self.load_books, bg="#2980b9", fg="white").pack(side="left", padx=10)

        self.tree = ttk.Treeview(self, columns=("ID", "Title", "Author", "Year", "ISBN", "Date"), show="headings")
        for col in ["ID", "Title", "Author", "Year", "ISBN", "Date"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        self.load_books()

    def add_book(self):
        if not self.title_var.get() or not self.author_var.get():
            messagebox.showwarning("Input Error", "Title and Author are required")
            return
        conn = sqlite3.connect("library.db")
        cursor = conn.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS books (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, author TEXT, year TEXT, isbn TEXT, date_added TEXT)")
        cursor.execute("INSERT INTO books (title, author, year, isbn, date_added) VALUES (?, ?, ?, ?, ?)",
                       (self.title_var.get(), self.author_var.get(), self.year_var.get(), self.isbn_var.get(), datetime.now().strftime("%Y-%m-%d")))
        conn.commit()
        conn.close()
        self.load_books()
        messagebox.showinfo("Success", "Book added successfully")

    def load_books(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        conn = sqlite3.connect("library.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM books")
        rows = cursor.fetchall()
        conn.close()
        for row in rows:
            self.tree.insert("", "end", values=row)
