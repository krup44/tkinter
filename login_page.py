import tkinter as tk
from tkinter import messagebox
from Main_page import MainPage

class LoginPage(tk.Frame):
    def __init__(self, master, controller):
        super().__init__(master)
        self.controller = controller
        self.configure(bg="#dff9fb")

        tk.Label(self, text="📚 Library Login", font=("Segoe UI", 18, "bold"), bg="#dff9fb", fg="#2c3e50").pack(pady=30)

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
