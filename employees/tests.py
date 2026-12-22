from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase

from .models import Employee


class EmployeeSignalTests(TestCase):

    def test_creating_custom_user_creates_employee(self):
        user = get_user_model().objects.create_user(
            username='emp2',
            password='test1234',
        )

        employee = Employee.objects.get(user=user)

        self.assertEqual(employee.department, 'New')
        self.assertEqual(employee.salary, 0)

    @patch('builtins.print')
    def test_deleting_user_reports_cascaded_employee_deletion(self, mock_print):
        user = get_user_model().objects.create_user(
            username='emp3',
            password='test1234',
        )
        Employee.objects.create(
            user=user,
            department='New',
            salary=0,
        )

        user.delete()

        mock_print.assert_any_call(
            'Employee emp3 was deleted.'
        )
