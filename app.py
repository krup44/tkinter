import tkinter as tk
from login_page import LoginPage
from Main_page import MainPage
from member_page import MemberPage
from report_page import ReportPage

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("📘 Library Management System")
        self.geometry("1100x700")
        self.resizable(True, True)

        container = tk.Frame(self)
        container.pack(fill="both", expand=True)

        self.frames = {}
        for F in (LoginPage, MainPage, MemberPage, ReportPage):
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
