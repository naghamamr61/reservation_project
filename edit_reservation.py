import tkinter as tk
from tkinter import messagebox
import database

class EditReservationPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        tk.Label(self, text="Edit Reservation", font=("Arial", 16)).pack(pady=10)
        form = tk.Frame(self)
        form.pack(pady=10)

        labels = ["Name", "Flight Number", "Departure", "Destination", "Date (YYYY-MM-DD)", "Seat Number"]
        self.entries = {}
        for i, label in enumerate(labels):
            tk.Label(form, text=label).grid(row=i, column=0, sticky="e", padx=5, pady=5)
            e = tk.Entry(form, width=40)
            e.grid(row=i, column=1, padx=5, pady=5)
            self.entries[label] = e

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=8)
        tk.Button(btn_frame, text="Update", command=self.update).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Back", command=lambda: controller.show_frame("ReservationsPage")).pack(side="left", padx=5)

        self.current_id = None

    def refresh(self, reservation_id=None):
        if reservation_id is None:
            return
        self.current_id = reservation_id
        row = database.get_reservation_by_id(reservation_id)
        if row:
            _, name, flight_number, departure, destination, date, seat_number = row
            mapping = {
                "Name": name, "Flight Number": flight_number, "Departure": departure,
                "Destination": destination, "Date (YYYY-MM-DD)": date, "Seat Number": seat_number
            }
            for k, val in mapping.items():
                e = self.entries[k]
                e.delete(0, "end")
                e.insert(0, val or "")

    def update(self):
        if self.current_id is None:
            return
        name = self.entries["Name"].get().strip()
        flight_number = self.entries["Flight Number"].get().strip()
        departure = self.entries["Departure"].get().strip()
        destination = self.entries["Destination"].get().strip()
        date = self.entries["Date (YYYY-MM-DD)"].get().strip()
        seat_number = self.entries["Seat Number"].get().strip()

        database.update_reservation(self.current_id, name, flight_number, departure, destination, date, seat_number)
        messagebox.showinfo("Updated", "Reservation updated successfully.")
        self.controller.show_frame("ReservationsPage")
