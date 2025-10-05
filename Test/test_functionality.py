import unittest

from hospital_record_functionality.functionality import Doctor


class TestDoctor(unittest.TestCase):

    def test_that_you_can_register_a_doctor(self):
        self.doctor = Doctor()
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
        self.assertFalse(response[0]["Availability"])
