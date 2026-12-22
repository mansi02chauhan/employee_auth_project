from rest_framework import serializers
from .models import Employee


class EmployeeSerializer(serializers.ModelSerializer):

    username = serializers.CharField(
        source='user.username',
        read_only=True
    )

    class Meta:
        model = Employee
        fields = [
            'id',
            'user',
            'username',
            'department',
            'salary',
        ]