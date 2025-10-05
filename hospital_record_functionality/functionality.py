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
        doctor = {
            "Doctor Name": doctor_name,
            "Doctor Contact Info": doctor_contact_info,
            "Department": department_name,
            "Availability": True
        }
        self.doctor_registration_validation(doctor_name, doctor_contact_info, department_name)
        self.doctors.append(doctor)
        return f"Registration Successful your ID Number is {len(self.doctors) + 1}"

    def view_registered_doctors(self):
        return self.doctors

    def log_doctors_availability(self, doctor_id, is_available):
        doctor_id = doctor_id - 1
        if is_available:
            self.doctors[doctor_id]["Availability"]= True
        else:
            self.doctors[doctor_id]["Availability"] = False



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
