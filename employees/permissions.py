from rest_framework.permissions import BasePermission


class EmployeeRolePermission(BasePermission):

    def has_permission(self, request, view):

        role = request.user.role

        if role == 'admin':
            return True

        if role == 'manager':
            return view.action != 'destroy'

        if role == 'employee':
            return view.action in ['list', 'retrieve']

        return False

    def has_object_permission(self, request, view, obj):

        if request.user.role in ['admin', 'manager']:
            return True

        if request.user.role == 'employee':
            return obj.user == request.user

        return False