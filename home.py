import tkinter as tk
from tkinter import ttk

class HomePage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        header = tk.Label(self, text="✈️ Flight Reservation System", font=("Arial", 20))
        header.pack(pady=20)

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=30)

        ttk.Button(btn_frame, text="Book Flight", command=lambda: controller.show_frame("BookingPage")).grid(row=0, column=0, padx=10, pady=10)
        ttk.Button(btn_frame, text="View Reservations", command=lambda: controller.show_frame("ReservationsPage")).grid(row=0, column=1, padx=10, pady=10)
