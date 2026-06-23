from tkinter import *

def open_doctor_form():
    window = Toplevel()
    window.title("Doctor Form")
    window.geometry("300x250")

    Label(window, text="Doctor ID").pack()
    Entry(window).pack()

    Label(window, text="Doctor Name").pack()
    Entry(window).pack()

    Label(window, text="Specialization").pack()
    Entry(window).pack()

    Button(window, text="Save").pack(pady=10)