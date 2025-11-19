from django.utils import timezone
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings
# apps/accounts/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'System Administrator'),
        ('hod', 'Head of Department'),
        ('head_teacher', 'Head Teacher'),
        ('teacher', 'Teacher'),
        ('student', 'Student'),
        ('parent', 'Parent'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='teacher')
    phone_number = models.CharField(max_length=15, blank=True)
    must_change_password = models.BooleanField(default=True)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(
        default=timezone.now
        )
    groups = models.ManyToManyField(
        'auth.Group',
        verbose_name=('groups'),
        blank=True,
        help_text=(
            'The groups this user belongs to. A user will get all permissions '
            'granted to each of their groups.'
        ),
        related_name="custom_user_set", 
        related_query_name="user",
    )
    
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        verbose_name=('user permissions'),
        blank=True,
        help_text=('Specific permissions for this user.'),
        related_name="custom_user_permissions_set",
        related_query_name="user",
    )
       
    def get_profile(self):
        """Get the associated profile based on role"""
        if hasattr(self, 'adminprofile'):
            return self.adminprofile
        elif hasattr(self, 'teacherprofile'):
            return self.teacherprofile
        elif hasattr(self, 'studentprofile'):
            return self.studentprofile
        elif hasattr(self, 'parentprofile'):
            return self.parentprofile
        return None

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"

class UserProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')
    profile_picture = models.ImageField(upload_to='profiles/', null=True, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    address = models.TextField(blank=True)
    bio = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"
class AdminProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='adminprofile')
    department = models.CharField(max_length=100, blank=True)
    can_manage_website = models.BooleanField(default=True)
    can_manage_users = models.BooleanField(default=True)
    can_manage_academic = models.BooleanField(default=True)
    
    def __str__(self):
        return f"Admin Profile - {self.user.get_full_name()}"

class TeacherProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='teacherprofile')
    staff_id = models.CharField(max_length=20, unique=True)
    qualification = models.CharField(max_length=100, blank=True)
    specialization = models.CharField(max_length=100, blank=True)
    date_of_joining = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f"Teacher {self.staff_id} - {self.user.get_full_name()}"

class StudentProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='studentprofile')
    admission_number = models.CharField(max_length=20, unique=True)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=10, choices=[('male', 'Male'), ('female', 'Female')])
    address = models.TextField(blank=True)
    enrollment_date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f"Student {self.admission_number} - {self.user.get_full_name()}"

class ParentProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='parentprofile')
    occupation = models.CharField(max_length=100, blank=True)
    emergency_contact = models.CharField(max_length=15, blank=True)
    
    def __str__(self):
        return f"Parent - {self.user.get_full_name()}"

class ParentChildRelationship(models.Model):
    parent = models.ForeignKey(ParentProfile, on_delete=models.CASCADE, related_name='children_relationships')
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='parent_relationships')
    relationship_type = models.CharField(max_length=20, choices=[
        ('father', 'Father'), 
        ('mother', 'Mother'), 
        ('guardian', 'Guardian')
    ])
    is_primary = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.parent.user.get_full_name()} - {self.student.user.get_full_name()} ({self.relationship_type})"
    
    class Meta:
        unique_together = ('parent', 'student')