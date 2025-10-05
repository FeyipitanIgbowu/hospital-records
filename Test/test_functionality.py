import unittest

from hospital_record_functionality.functionality import Doctor, Patient, HospitalRecord


class TestDoctor(unittest.TestCase):

    def test_that_you_can_register_a_doctor(self):
        self.doctor = Doctor()
        self.doctor.doctors = []
        response = self.doctor.doctor_registration("Feyipitan Igbowu", "09053293671", "Dental")
        self.assertEqual(response, "Registration Successful your ID Number is 1")

    def test_that_you_cannot_leave_some_fields_empty_while_registering_a_doctor_name(self):
        self.doctor = Doctor()
        self.assertRaises(ValueError, self.doctor.doctor_registration, "", "09053293671", "Dental")

    def test_that_you_cannot_leave_some_fields_empty_while_registering_a_doctors_contact_info(self):
        self.doctor = Doctor()
        self.assertRaises(ValueError, self.doctor.doctor_registration, "Feyipitan Igbowu", "", "Dental")

    def test_that_you_cannot_leave_some_fields_empty_while_registering_a_doctors_department(self):
        self.doctor = Doctor()
        self.assertRaises(ValueError, self.doctor.doctor_registration, "Feyipitan Igbowu", "09053293671", "")

    def test_that_you_can_view_registered_doctors(self):
        self.doctor = Doctor()
        self.doctor.doctor_registration("Feyipitan Igbowu", "09053293671", "Dental")
        response = self.doctor.view_registered_doctors()

        self.assertEqual(len(response),1)
        self.assertEqual(response[0]["Doctor Name"] , "Feyipitan Igbowu")
        self.assertEqual(response[0]["Doctor Contact Info"] , "09053293671")
        self.assertEqual(response[0]["Department"] , "Dental")

    def test_log_doctors_availability_updates_status(self):
        self.doctor = Doctor()
        self.doctor.doctors = [{
            "Doctor Name": "Feyipitan Igbowu",
            "Doctor Contact Info": "09053293671",
            "Department": "Dental",
            "Availability": True
        }]

        response = self.doctor.log_doctors_availability(1, False)
        self.assertEqual(response, "Doctor Feyipitan Igbowu availability set to False")


class TestPatient(unittest.TestCase):
    def test_that_patient_is_registered(self):
        self.patient = Patient()
        response = self.patient.register_patient("Feyipitan Igbowu", "09053293671",23,"Checkup")
        self.assertEqual(response, "Registration Successful")

    def test_that_patient_must_fill_the_patient_name_field(self):
        self.patient = Patient()
        self.assertRaises(ValueError, self.patient.register_patient, "", "09053293671",23,"Checkup")

    def test_that_patient_must_fill_the_patient_contact_info_field(self):
        self.patient = Patient()
        self.assertRaises(ValueError, self.patient.register_patient, "Tamara", "",23,"Checkup")

    def test_that_patient_must_fill_the_age_field(self):
        self.patient = Patient()
        self.assertRaises(ValueError, self.patient.register_patient, "Feyi", "09053293671","","Checkup")

    def test_that_patient_must_fill_the_reason_for_visit_field(self):
        self.patient = Patient()
        self.assertRaises(ValueError, self.patient.register_patient, "Feyipitan Igbowu","09053293671",22,"")

class TestAppointment(unittest.TestCase):
    def test_that_you_can_set_appointment(self):
        self.hospital = HospitalRecord()
        self.hospital.doctor.doctor_registration("Feyipitan Igbowu", "09053293671", "Dental")
        self.hospital.doctor.doctors = [{
            "Doctor Name": "Feyisayo Igbowu",
            "Doctor Contact Info": "09053293671",
            "Department": "Dental",
            "Availability": True
        }]
        self.hospital.patient.register_patient("Feyipitan Igbowu", "09053293671",23,"Checkup")
        response = self.hospital.book_appointment(1, "Feyipitan Igbowu","2025-01-18", "8:00")
        self.assertEqual(response, "Appointment booked with Dr Feyisayo Igbowu for Feyipitan Igbowu")

    def test_that_you_cannot_book_an_appointment_with_a_doctor_that_is_unavailable(self):
        self.hospital = HospitalRecord()
        self.hospital.doctor.doctor_registration("Feyisayo Igbowu", "09053293671", "Dental")
        self.hospital.doctor.doctors[0]["Availability"] = False
        self.hospital.patient.register_patient("Feyipitan Igbowu", "09053293671", 23, "Checkup")
        self.assertRaises(ValueError, self.hospital.book_appointment,1, "Feyipitan Igbowu","2025-01-18", "8:00" )


    def


