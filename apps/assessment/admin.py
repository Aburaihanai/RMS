from django.contrib import admin
from .models import AssessmentType, GradingSystem, SubjectAssessmentConfig, StudentEnrollment, AssessmentScore, SkillsAssessment

@admin.register(AssessmentType)
class AssessmentTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'category', 'default_weight', 'is_active')
    list_filter = ('category', 'is_active')

@admin.register(GradingSystem)
class GradingSystemAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_default')

@admin.register(SubjectAssessmentConfig)
class SubjectAssessmentConfigAdmin(admin.ModelAdmin):
    list_display = ('subject', 'class_info', 'term', 'ca1_weight', 'exam_weight')
    list_filter = ('academic_session', 'term')
    
    def class_info(self, obj):
        return "Global Config" # Or customize if config is per class

@admin.register(StudentEnrollment)
class StudentEnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'class_enrolled', 'teacher')
    search_fields = ('student__admission_number', 'subject__name')
    list_filter = ('class_enrolled', 'subject')

@admin.register(AssessmentScore)
class AssessmentScoreAdmin(admin.ModelAdmin):
    list_display = ('enrollment', 'assessment_type', 'score', 'percentage', 'is_submitted')
    list_filter = ('assessment_type', 'is_submitted')