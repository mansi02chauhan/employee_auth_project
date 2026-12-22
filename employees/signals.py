from django.conf import settings
from django.db.models.signals import m2m_changed, post_save, post_delete
from django.dispatch import receiver
from .models import Employee


# 1) New user -> automatically create its Employee profile
@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_employee_for_user(sender, instance, created, **kwargs):
    if created:
        Employee.objects.get_or_create(user=instance, defaults={"department": "IT"})


# 2) Employee saved -> react to create vs update
@receiver(post_save, sender=Employee)
def employee_saved(sender, instance, created, **kwargs):
    if created:
        print(f"Employee created: {instance.user.username}")
    else:
        print(f"Employee updated: {instance.user.username}")


# 3) Employee deleted -> cleanup / log
@receiver(post_delete, sender=Employee)
def employee_deleted(sender, instance, **kwargs):
    print(f"Employee deleted: {instance.user_id}")


# 4) Skills (many-to-many) changed
@receiver(m2m_changed, sender=Employee.skills.through)
def employee_skills_changed(sender, instance, action, **kwargs):

    if action == "post_add":
        print("New skills added!")

    elif action == "post_remove":
        print("Skills removed!")

    elif action == "post_clear":
        print("All skills removed!")
