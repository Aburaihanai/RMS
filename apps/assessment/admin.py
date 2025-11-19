# apps/assessment/admin.py
from django.contrib import admin
from .models import AssessmentType

@admin.register(AssessmentType)
class AssessmentTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'weight', 'description']
    list_editable = ['weight']
    search_fields = ['name']