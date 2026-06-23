from tkinter import *

def open_appointment_form():
    window = Toplevel()
    window.title("Appointment Form")
    window.geometry("300x250")

    Label(window, text="Patient Name").pack()
    Entry(window).pack()

    Label(window, text="Doctor Name").pack()
    Entry(window).pack()

    Label(window, text="Appointment Date").pack()
    Entry(window).pack()

    Button(window, text="Book").pack(pady=10)