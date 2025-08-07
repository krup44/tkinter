# Full working version of the Library Management System

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sqlite3, csv
from datetime import datetime
from tkcalendar import DateEntry
import json, os

# -------------------- LOGIN PAGE -------------------- #
class LoginPage(tk.Frame):
    def __init__(self, master, controller):
        super().__init__(master)
        self.controller = controller
        self.configure(bg="#dff9fb")

        tk.Label(self, text="\ud83d\udcda Library Login", font=("Segoe UI", 18, "bold"), bg="#dff9fb", fg="#2c3e50").pack(pady=30)

        tk.Label(self, text="Username", font=("Segoe UI", 12), bg="#dff9fb").pack()
        self.username_entry = tk.Entry(self, font=("Segoe UI", 12))
        self.username_entry.pack(pady=5)

        tk.Label(self, text="Password", font=("Segoe UI", 12), bg="#dff9fb").pack()
        self.password_entry = tk.Entry(self, show="*", font=("Segoe UI", 12))
        self.password_entry.pack(pady=5)

        tk.Button(self, text="Login", font=("Segoe UI", 12, "bold"), bg="#0984e3", fg="white",
                  command=self.check_login).pack(pady=20)

    def check_login(self):
        user = self.username_entry.get()
        pwd = self.password_entry.get()
        if user == "admin" and pwd == "1234":
            self.controller.show_frame(MainPage)
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")
  #----------------------main page----------------------          
class MainPage(tk.Frame):
    def __init__(self, master, controller):
        super().__init__(master)
        self.controller = controller
        self.configure(bg="#ecf0f1")

        nav = tk.Frame(self, bg="#dff9fb")
        nav.pack(fill="x", padx=10, pady=5)
        tk.Button(nav, text="👥 Members", command=lambda: controller.show_frame(MembersPage)).pack(side="left", padx=5)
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
        cursor.execute("CREATE TABLE IF NOT EXISTS books (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, author TEXT, year TEXT, isbn TEXT, date_added TEXT)")
        cursor.execute("SELECT * FROM books")
        rows = cursor.fetchall()
        conn.close()
        for row in rows:
            self.tree.insert("", "end", values=row)



# -------------------- MEMBERS PAGE -------------------- #
class MembersPage(tk.Frame):
    def __init__(self, master, controller):
        super().__init__(master)
        self.controller = controller
        self.configure(bg="#ecf0f1")

        nav = tk.Frame(self, bg="#dff9fb")
        nav.pack(fill="x", padx=10, pady=5)
        tk.Button(nav, text="🏠 Main", command=lambda: controller.show_frame(MainPage)).pack(side="left", padx=5)
        tk.Button(nav, text="📊 Reports", command=lambda: controller.show_frame(ReportPage)).pack(side="left", padx=5)
        tk.Button(nav, text="🔐 Logout", command=lambda: controller.show_frame(LoginPage)).pack(side="right", padx=5)

        tk.Label(self, text="👥 Member Management", font=("Segoe UI", 16, "bold"), bg="#ecf0f1").pack(pady=20)

        self.name_var = tk.StringVar()
        self.email_var = tk.StringVar()
        self.phone_var = tk.StringVar()

        form = tk.Frame(self, bg="#ecf0f1")
        form.pack(pady=10)

        tk.Label(form, text="Name", bg="#ecf0f1").grid(row=0, column=0)
        tk.Entry(form, textvariable=self.name_var).grid(row=0, column=1, padx=10)
        tk.Label(form, text="Email", bg="#ecf0f1").grid(row=0, column=2)
        tk.Entry(form, textvariable=self.email_var).grid(row=0, column=3, padx=10)
        tk.Label(form, text="Phone", bg="#ecf0f1").grid(row=0, column=4)
        tk.Entry(form, textvariable=self.phone_var).grid(row=0, column=5, padx=10)

        tk.Button(self, text="Add Member", command=self.add_member, bg="#27ae60", fg="white").pack(pady=10)

        self.member_table = ttk.Treeview(self, columns=("id", "name", "email", "phone", "join_date"), show="headings")
        for col in ["id", "name", "email", "phone", "join_date"]:
            self.member_table.heading(col, text=col.title())
            self.member_table.column(col, width=150)
        self.member_table.pack(fill="both", expand=True, padx=10, pady=10)

        self.fetch_members()

    def add_member(self):
        if not self.name_var.get():
            messagebox.showwarning("Input Error", "Name is required")
            return
        conn = sqlite3.connect("library.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO members (name, email, phone, join_date) VALUES (?, ?, ?, ?)",
                       (self.name_var.get(), self.email_var.get(), self.phone_var.get(), datetime.now().strftime("%Y-%m-%d")))
        conn.commit()
        conn.close()
        self.fetch_members()
        messagebox.showinfo("Success", "Member added successfully")

    def fetch_members(self):
        for item in self.member_table.get_children():
            self.member_table.delete(item)
        conn = sqlite3.connect("library.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM members")
        rows = cursor.fetchall()
        conn.close()
        for row in rows:
            self.member_table.insert("", "end", values=row)


# -------------------- REPORT PAGE -------------------- #
class ReportPage(tk.Frame):
    def __init__(self, master, controller):
        super().__init__(master)
        self.controller = controller
        self.configure(bg="#ecf0f1")

        nav = tk.Frame(self, bg="#dff9fb")
        nav.pack(fill="x", padx=10, pady=5)
        tk.Button(nav, text="🏠 Main", command=lambda: controller.show_frame(MainPage)).pack(side="left", padx=5)
        tk.Button(nav, text="👥 Members", command=lambda: controller.show_frame(MembersPage)).pack(side="left", padx=5)
        tk.Button(nav, text="🔐 Logout", command=lambda: controller.show_frame(LoginPage)).pack(side="right", padx=5)

        tk.Label(self, text="📊 Report Summary", font=("Segoe UI", 16, "bold"), bg="#ecf0f1").pack(pady=30)

        self.summary_label = tk.Label(self, font=("Segoe UI", 14), bg="#ecf0f1")
        self.summary_label.pack()
        self.update_summary()

    def update_summary(self):
        conn = sqlite3.connect("library.db")
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM books")
        books = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM members")
        members = cursor.fetchone()[0]
        conn.close()
        self.summary_label.config(text=f"📚 Total Books: {books}    👥 Total Members: {members}")


# -------------------- CONTROLLER -------------------- #
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("📘 Library Management System")
        self.geometry("1100x700")
        self.resizable(True, True)

        container = tk.Frame(self)
        container.pack(fill="both", expand=True)

        self.frames = {}
        for F in (LoginPage, MainPage, MembersPage, ReportPage):
            frame = F(master=container, controller=self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(LoginPage)

    def show_frame(self, page):
        frame = self.frames[page]
        frame.tkraise()


if __name__ == "__main__":
    app = App()
    app.mainloop()