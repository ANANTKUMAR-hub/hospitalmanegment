from tkinter import *

def open_patient_form():
    window = Toplevel()
    window.title("Patient Form")
    window.geometry("300x250")

    Label(window, text="Patient ID").pack()
    Entry(window).pack()

    Label(window, text="Patient Name").pack()
    Entry(window).pack()

    Label(window, text="Age").pack()
    Entry(window).pack()

    Button(window, text="Save").pack(pady=10)