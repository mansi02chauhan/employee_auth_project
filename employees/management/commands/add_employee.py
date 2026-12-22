from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from employees.models import Employee

User = get_user_model()

class Command(BaseCommand):
    help = "Adds one employee"

    def add_arguments(self, parser):
        parser.add_argument("username")                         # required
        parser.add_argument("--department", default="IT")       # optional
        parser.add_argument("--salary", type=int, default=30000)

    def handle(self, *args, **options):
        username = options["username"]
        if User.objects.filter(username=username).exists():
            raise CommandError(f"{username} already exists")

        user = User.objects.create_user(username=username)
        # update_or_create also works if your signal already made the Employee
        Employee.objects.update_or_create(user=user, defaults={
            "department": options["department"],
            "salary": options["salary"],
        })
        self.stdout.write(self.style.SUCCESS(f"Added {username}"))