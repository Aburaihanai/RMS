# apps/accounts/admin.py (UPDATED)
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html
from .models import CustomUser, AdminProfile, TeacherProfile, StudentProfile, ParentProfile, ParentChildRelationship

class AdminProfileInline(admin.StackedInline):
    model = AdminProfile
    can_delete = False
    verbose_name_plural = 'Admin Profile'
    fields = ['department', 'can_manage_website', 'can_manage_users', 'can_manage_academic']

class TeacherProfileInline(admin.StackedInline):
    model = TeacherProfile
    can_delete = False
    verbose_name_plural = 'Teacher Profile'
    fields = ['staff_id', 'qualification', 'specialization', 'date_of_joining', 'is_active']

class StudentProfileInline(admin.StackedInline):
    model = StudentProfile
    can_delete = False
    verbose_name_plural = 'Student Profile'
    fields = ['admission_number', 'date_of_birth', 'gender', 'address', 'is_active']

class ParentProfileInline(admin.StackedInline):
    model = ParentProfile
    can_delete = False
    verbose_name_plural = 'Parent Profile'
    fields = ['occupation', 'emergency_contact']

@admin.register(CustomUser)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'email', 'first_name', 'last_name', 'role', 'is_verified', 'is_active', 'created_at']
    list_filter = ['role', 'is_verified', 'is_active', 'created_at']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    ordering = ['-created_at']
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Additional Information', {
            'fields': ('role', 'phone_number', 'must_change_password', 'is_verified')
        }),
    )
    
    def get_inlines(self, request, obj):
        if obj:
            if obj.role == 'admin':
                return [AdminProfileInline]
            elif obj.role == 'teacher':
                return [TeacherProfileInline]
            elif obj.role == 'student':
                return [StudentProfileInline]
            elif obj.role == 'parent':
                return [ParentProfileInline]
        return []

# Register the profile models for autocomplete fields
@admin.register(TeacherProfile)
class TeacherProfileAdmin(admin.ModelAdmin):
    list_display = ['staff_id', 'user_display', 'qualification', 'specialization', 'is_active']
    list_filter = ['is_active', 'date_of_joining']
    search_fields = ['staff_id', 'user__first_name', 'user__last_name', 'user__email']
    list_editable = ['is_active']
    
    def user_display(self, obj):
        return obj.user.get_full_name()
    user_display.short_description = 'Teacher Name'

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ['admission_number', 'user_display', 'gender', 'enrollment_date', 'is_active']
    list_filter = ['is_active', 'gender', 'enrollment_date']
    search_fields = ['admission_number', 'user__first_name', 'user__last_name']
    list_editable = ['is_active']
    
    def user_display(self, obj):
        return obj.user.get_full_name()
    user_display.short_description = 'Student Name'

@admin.register(ParentProfile)
class ParentProfileAdmin(admin.ModelAdmin):
    list_display = ['user_display', 'occupation', 'emergency_contact']
    search_fields = ['user__first_name', 'user__last_name', 'user__email', 'occupation']
    
    def user_display(self, obj):
        return obj.user.get_full_name()
    user_display.short_description = 'Parent Name'

@admin.register(ParentChildRelationship)
class ParentChildRelationshipAdmin(admin.ModelAdmin):
    list_display = ['parent_display', 'student_display', 'relationship_type', 'is_primary', 'created_at']
    list_filter = ['relationship_type', 'is_primary', 'created_at']
    search_fields = [
        'parent__user__first_name', 
        'parent__user__last_name', 
        'student__user__first_name', 
        'student__user__last_name'
    ]
    autocomplete_fields = ['parent', 'student']
    
    def parent_display(self, obj):
        return obj.parent.user.get_full_name()
    parent_display.short_description = 'Parent'
    
    def student_display(self, obj):
        return obj.student.user.get_full_name()
    student_display.short_description = 'Student'

@admin.register(AdminProfile)
class AdminProfileAdmin(admin.ModelAdmin):
    list_display = ['user_display', 'department', 'can_manage_website', 'can_manage_users']
    list_filter = ['can_manage_website', 'can_manage_users']
    search_fields = ['user__first_name', 'user__last_name', 'department']
    
    def user_display(self, obj):
        return obj.user.get_full_name()
    user_display.short_description = 'Admin Name'