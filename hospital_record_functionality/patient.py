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