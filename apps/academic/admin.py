# apps/academic/admin.py
from django.contrib import admin
from django.utils.html import format_html
from import_export.admin import ImportExportModelAdmin
from .models import School, AcademicSession, Term, Department, Class, Subject, ClassSubject

@admin.register(School)
class SchoolAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'phone', 'email', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'code', 'email']
    list_editable = ['is_active']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'code', 'address')
        }),
        ('Contact Information', {
            'fields': ('phone', 'email', 'principal_name')
        }),
        ('Additional Information', {
            'fields': ('established_year', 'is_active')
        }),
    )

@admin.register(AcademicSession)
class AcademicSessionAdmin(admin.ModelAdmin):
    list_display = ['name', 'start_date', 'end_date', 'is_current', 'created_at']
    list_filter = ['is_current', 'created_at']
    search_fields = ['name']
    list_editable = ['is_current']
    
    def save_model(self, request, obj, form, change):
        if obj.is_current:
            # Ensure only one current session
            AcademicSession.objects.filter(is_current=True).update(is_current=False)
        super().save_model(request, obj, form, change)

@admin.register(Term)
class TermAdmin(admin.ModelAdmin):
    list_display = ['name', 'academic_session', 'start_date', 'end_date', 'is_active', 'created_at']
    list_filter = ['is_active', 'academic_session', 'created_at']
    search_fields = ['name', 'academic_session__name']
    list_editable = ['is_active']
    
    def save_model(self, request, obj, form, change):
        if obj.is_active:
            # Ensure only one active term
            Term.objects.filter(is_active=True).update(is_active=False)
        super().save_model(request, obj, form, change)

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'hod', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'code']
    list_editable = ['is_active']
    autocomplete_fields = ['hod']

@admin.register(Class)
class ClassAdmin(admin.ModelAdmin):
    list_display = ['name', 'level', 'department', 'class_teacher', 'capacity', 'current_student_count', 'is_active']
    list_filter = ['level', 'is_active', 'department', 'created_at']
    search_fields = ['name', 'department__name']
    list_editable = ['is_active']
    autocomplete_fields = ['class_teacher', 'department']
    
    def current_student_count(self, obj):
        return obj.current_student_count()
    current_student_count.short_description = 'Students'

@admin.register(Subject)
class SubjectAdmin(ImportExportModelAdmin):
    list_display = ['name', 'code', 'department', 'is_core', 'credits', 'is_active', 'created_at']
    list_filter = ['is_core', 'is_active', 'department', 'created_at']
    search_fields = ['name', 'code']
    list_editable = ['is_core', 'credits', 'is_active']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'code', 'department')
        }),
        ('Subject Details', {
            'fields': ('description', 'is_core', 'credits', 'is_active')
        }),
    )

@admin.register(ClassSubject)
class ClassSubjectAdmin(admin.ModelAdmin):
    list_display = ['class_info', 'subject', 'teacher', 'is_compulsory', 'created_at']
    list_filter = ['is_compulsory', 'class_info', 'subject', 'created_at']
    search_fields = ['class_info__name', 'subject__name']
    autocomplete_fields = ['class_info', 'subject', 'teacher']