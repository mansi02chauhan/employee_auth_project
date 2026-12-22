from django.core.management.base import BaseCommand, CommandError
from employees.models import Employee


class Command(BaseCommand):

    help = 'Delete employee using employee ID'

    def add_arguments(self, parser):

        parser.add_argument(
            'employee_id',
            type=int,
            help='Employee ID'
        )

    def handle(self, *args, **options):

        employee_id = options['employee_id']

        try:

            employee = Employee.objects.get(
                id=employee_id
            )

        except Employee.DoesNotExist:

            raise CommandError(
                f'Employee with ID {employee_id} does not exist'
            )

        username = employee.user.username

        employee.delete()

        self.stdout.write(
            self.style.SUCCESS(
                f'Employee {username} deleted successfully!'
            )
        )