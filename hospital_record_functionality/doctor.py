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