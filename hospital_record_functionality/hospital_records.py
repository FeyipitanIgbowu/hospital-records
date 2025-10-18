from datetime import datetime
from hospital_record_functionality.patient import Patient
from hospital_record_functionality.doctor import Doctor

class HospitalRecord:
    def __init__(self):
        self.doctor = Doctor()
        self.patient = Patient()
        self.appointments = []

    def validate_date(self, date):
        try:
            valid_date = datetime.strptime(date, "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("Invalid date format.")

    def validate_time(self, time):
        try:
            valid_time = datetime.strptime(time, "%H:%M").time()
        except ValueError:
            raise ValueError("Invalid time format.")

    def book_appointment(self, doctor_id, patient_name, date, time):
        self.doctor.doctor_validation(doctor_id)
        self.patient.patient_validation(patient_name)
        self.validate_date(date)
        self.validate_time(time)
        self.doctor.availability_of_doctor(doctor_id)

        for appointment in self.appointments:
            if appointment["Doctor ID"] == doctor_id and appointment["Appointment Time"] == time:
                raise ValueError("This time slot is already booked for this doctor.")

        doctor_name = self.doctor.doctors[doctor_id - 1]["Doctor Name"]
        appointment = {
            "Doctor ID": doctor_id,
            "Doctor Name": doctor_name,
            "Patient Name": patient_name,
            "Appointment Date": date,
            "Appointment Time": time
        }
        self.appointments.append(appointment)
        return f"Appointment booked with Dr {doctor_name} for {patient_name}"

