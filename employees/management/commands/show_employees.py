from django.core.management.base import BaseCommand
from employees.models import Employee


class Command(BaseCommand):

    help = 'Display all employees'

    def handle(self, *args, **kwargs):

        employees = Employee.objects.all()

        if not employees.exists():

            self.stdout.write(
                self.style.WARNING(
                    'No employees found!'
                )
            )

            return

        for employee in employees:

            self.stdout.write(
                f'ID: {employee.id}, '
                f'Name: {employee.user.username}, '
                f'Department: {employee.department}, '
                f'Salary: {employee.salary}'
            )

        self.stdout.write(
            self.style.SUCCESS(
                'Employees displayed successfully!'
            )
        )