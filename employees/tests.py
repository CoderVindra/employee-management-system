from rest_framework.test import APITestCase
from rest_framework import status
from .models import Employee, Department
from decimal import Decimal
from datetime import date


class EmployeeAPITestCases(APITestCase):

    def setUp(self):
        self.department = Department.objects.create(
            name="IT",
            location="Pune"
        )

        self.employee = Employee.objects.create(
            name="Rahul",
            email="rahul@gmail.com",
            age=25,
            salary=Decimal("75000.00"),
            joining_date=date(2024,1,15),
            department=self.department
        )

    def test_employee_list_api_returns_200(self):
        response = self.client.get("/api/employees/")

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertTrue(response.data)
        self.assertEqual(len(response.data), 1)
        self.assertIsInstance(response.data, list)
        self.assertIn("id", response.data[0])

    def test_employee_name(self):
        resp = self.client.get("/api/employees/")

        self.assertIn("Rahul", resp.data[0]["name"])