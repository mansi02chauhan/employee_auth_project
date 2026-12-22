from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated

from .models import Employee
from .serializers import EmployeeSerializer
from .permissions import EmployeeRolePermission


class EmployeeViewSet(ModelViewSet):

    serializer_class = EmployeeSerializer

    permission_classes = [
        IsAuthenticated,
        EmployeeRolePermission
    ]

    def get_queryset(self):

        user = self.request.user

        if user.role in ['admin', 'manager']:
            return Employee.objects.all()

        return Employee.objects.filter(user=user)