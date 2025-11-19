# apps/core/permissions.py
from django.contrib.auth.mixins import UserPassesTestMixin

class RoleRequiredMixin(UserPassesTestMixin):
    """Mixin to require specific user roles"""
    allowed_roles = []
    
    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.role in self.allowed_roles

class AdminRequiredMixin(RoleRequiredMixin):
    allowed_roles = ['admin']

class HODRequiredMixin(RoleRequiredMixin):
    allowed_roles = ['admin', 'hod']

class TeacherRequiredMixin(RoleRequiredMixin):
    allowed_roles = ['admin', 'hod', 'head_teacher', 'teacher']

class StaffRequiredMixin(RoleRequiredMixin):
    allowed_roles = ['admin', 'hod', 'head_teacher', 'teacher']