from decimal import Decimal
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from employees.models import Employee

class Command(BaseCommand):
    help = "Raises salary for one department"

    def add_arguments(self, parser):
        parser.add_argument("department")
        parser.add_argument("--percent", type=int, default=5)
        parser.add_argument("--dry-run", action="store_true",
                            help="Show changes without saving")

    def handle(self, *args, **options):
        percent = options["percent"]
        if percent <= 0:
            raise CommandError("Percent must be more than 0")

        employees = Employee.objects.filter(department=options["department"])
        if not employees.exists():
            raise CommandError("No employees in that department")

        with transaction.atomic():          # save all, or save none
            for emp in employees:
                old = emp.salary
                new = old * (100 + percent) / 100
                emp.salary = new.quantize(Decimal("0.01"))   # 2 decimals
                self.stdout.write(f"{emp.user.username}: {old} -> {emp.salary}")
                if not options["dry_run"]:
                    emp.save()

        if options["dry_run"]:
            self.stdout.write(self.style.WARNING("Dry run: nothing saved"))
        else:
            self.stdout.write(self.style.SUCCESS("Salaries updated"))