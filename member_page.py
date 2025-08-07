import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import sqlite3

from Main_page import MainPage
from report_page import ReportPage
from login_page import LoginPage

class MemberPage(tk.Frame):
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
