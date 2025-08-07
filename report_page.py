import tkinter as tk
import sqlite3

from Main_page import MainPage
from member_page import MemberPage
from login_page import LoginPage

class ReportPage(tk.Frame):
    def __init__(self, master, controller):
        super().__init__(master)
        self.controller = controller
        self.configure(bg="#ecf0f1")

        nav = tk.Frame(self, bg="#dff9fb")
        nav.pack(fill="x", padx=10, pady=5)
        tk.Button(nav, text="🏠 Main", command=lambda: controller.show_frame(MainPage)).pack(side="left", padx=5)
        tk.Button(nav, text="👥 Members", command=lambda: controller.show_frame(MemberPage)).pack(side="left", padx=5)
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
