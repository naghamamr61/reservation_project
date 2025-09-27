import tkinter as tk
from tkinter import ttk, messagebox
import database

class ReservationsPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        tk.Label(self, text="All Reservations", font=("Arial", 16)).pack(pady=10)

        cols = ("id", "name", "flight_number", "departure", "destination", "date", "seat_number")
        self.tree = ttk.Treeview(self, columns=cols, show="headings")
        for col in cols:
            self.tree.heading(col, text=col.title())
            self.tree.column(col, width=110, anchor="center")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=8)
        tk.Button(btn_frame, text="Edit Selected", command=self.edit_selected).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Delete Selected", command=self.delete_selected).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Back", command=lambda: controller.show_frame("HomePage")).pack(side="left", padx=5)

    def refresh(self, **kwargs):
        for i in self.tree.get_children():
            self.tree.delete(i)
        rows = database.get_all_reservations()
        for row in rows:
            self.tree.insert("", "end", values=row)

    def get_selected_id(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Select", "Please select a reservation first.")
            return None
        return self.tree.item(sel[0])["values"][0]

    def edit_selected(self):
        res_id = self.get_selected_id()
        if res_id:
            self.controller.show_frame("EditReservationPage", reservation_id=res_id)

    def delete_selected(self):
        res_id = self.get_selected_id()
        if res_id and messagebox.askyesno("Confirm", "Are you sure you want to delete this reservation?"):
            database.delete_reservation(res_id)
            self.refresh()
