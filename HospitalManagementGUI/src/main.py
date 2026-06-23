from tkinter import *
from gui.patient_form import open_patient_form
from gui.doctor_form import open_doctor_form
from gui.appointment_form import open_appointment_form

root = Tk()
root.title("Hospital Management System")
root.geometry("400x300")

Label(root, text="Hospital Management System", font=("Arial", 16)).pack(pady=20)

Button(root, text="Patient Form", command=open_patient_form).pack(pady=10)
Button(root, text="Doctor Form", command=open_doctor_form).pack(pady=10)
Button(root, text="Appointment Form", command=open_appointment_form).pack(pady=10)

root.mainloop()