from datetime import datetime
class Doctor:
    def __init__(self):
        self.doctors = []

    def doctor_registration_validation(self, doctor_name, doctor_contact_info, department_name):
        if not doctor_name:
            raise ValueError("Doctor name is required")
        elif not doctor_contact_info:
            raise ValueError("Doctor contact info is required")
        elif not department_name:
            raise ValueError("Doctor department name is required")

    def doctor_registration(self, doctor_name, doctor_contact_info, department_name):
        doctor_id = len(self.doctors) + 1
        doctor = {
            "Doctor ID": doctor_id,
            "Doctor Name": doctor_name,
            "Doctor Contact Info": doctor_contact_info,
            "Department": department_name,
            "Availability": True
        }
        self.doctor_registration_validation(doctor_name, doctor_contact_info, department_name)
        self.doctors.append(doctor)
        return f"Registration Successful your ID Number is {doctor['Doctor ID']}"

    def view_registered_doctors(self):
        return self.doctors

    def log_doctors_availability(self, doctor_id, is_available):
        doctor_index = doctor_id - 1
        if doctor_index < 0 or doctor_index >= len(self.doctors):
            raise ValueError(f"Doctor ID {doctor_id} is invalid. No such doctor registered.")
        if is_available:
            self.doctors[doctor_index]["Availability"]= True
        else:
            self.doctors[doctor_index]["Availability"] = False
        return f"Doctor {self.doctors[doctor_index]['Doctor Name']} availability set to {self.doctors[doctor_index]['Availability']}"

    def availability_of_doctor(self, doctor_id):
        doctor_index = doctor_id - 1
        if not self.doctors[doctor_index]["Availability"]:
            raise ValueError("Doctor Is Not Available")

    def doctor_validation(self, doctor_id):
        doctor_index = doctor_id - 1
        if doctor_index < 0 or doctor_index >= len(self.doctors):
            raise ValueError(f"Doctor ID {doctor_id} is invalid. No such doctor registered.")

class Patient:
    def __init__(self):
        self.patients = []

    def patient_registration_validation(self, patient_name, patient_contact_info, patient_age, reason_for_visit):
        if not patient_name:
            raise ValueError("Patient Name is Required")
        elif not patient_contact_info:
            raise ValueError("Patient Contact Info is Required")
        elif not patient_age:
            raise ValueError("Patient Age is Required")
        elif not reason_for_visit:
            raise ValueError("Reason for Visit is Required")

    def register_patient(self, patient_name, patient_contact_info, patient_age, reason_for_visit):
        patient = {
            "patient_name": patient_name,
            "patient_contact_info": patient_contact_info,
            "patient_age": patient_age,
            "reason_for_visit": reason_for_visit
        }
        self.patient_registration_validation(patient_name, patient_contact_info, patient_age, reason_for_visit)
        self.patients.append(patient)
        return "Registration Successful"

    def patient_validation(self, patient_name):
        for patient in self.patients:
            if patient["patient_name"] == patient_name:
                return
        raise ValueError(f"Patient {patient_name} is invalid or not registered.")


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

    def

