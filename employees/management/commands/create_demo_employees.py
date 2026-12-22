from django.core.management.base import BaseCommand

from django.contrib.auth import get_user_model
from employees.models import Employee


User = get_user_model()


class Command(BaseCommand):

    help = 'Create demo employees'

    def handle(self, *args, **kwargs):

        employees_data = [
            {
                'username': 'raj',
                'email': 'raj@gmail.com',
                'department': 'IT',
                'salary': 25000,
            },
            {
                'username': 'amit',
                'email': 'amit@gmail.com',
                'department': 'HR',
                'salary': 30000,
            },
            {
                'username': 'priya',
                'email': 'priya@gmail.com',
                'department': 'Finance',
                'salary': 35000,
            },
        ]

        for data in employees_data:

            user, created = User.objects.get_or_create(
                username=data['username'],
                defaults={
                    'email': data['email'],
                    'role': 'employee',
                }
            )

            if created:
                user.set_unusable_password()
                user.save()

            Employee.objects.update_or_create(
                user=user,
                defaults={
                    'department': data['department'],
                    'salary': data['salary'],
                }
            )

            self.stdout.write(
                self.style.SUCCESS(
                    f"Employee {user.username} processed successfully!"
                )
            )

        self.stdout.write(
            self.style.SUCCESS(
                'Demo employee creation completed!'
            )
        )