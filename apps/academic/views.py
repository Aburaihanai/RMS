# apps/academic/views.py
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.shortcuts import redirect
from apps.core.permissions import AdminRequiredMixin, HODRequiredMixin
from .models import School, AcademicSession, Term, Department, Class, Subject

class SetupWizardView(LoginRequiredMixin, AdminRequiredMixin, TemplateView):
    template_name = 'academic/setup_wizard.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['school'] = School.objects.first()
        context['sessions'] = AcademicSession.objects.all()
        context['departments'] = Department.objects.all()
        context['classes'] = Class.objects.all()
        context['subjects'] = Subject.objects.all()
        return context

class SchoolManageView(LoginRequiredMixin, AdminRequiredMixin, TemplateView):
    template_name = 'academic/admin/school_manage.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['school'] = School.objects.first()
        return context

class ClassManageView(LoginRequiredMixin, HODRequiredMixin, TemplateView):
    template_name = 'academic/admin/class_manage.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['classes'] = Class.objects.select_related('department', 'class_teacher').all()
        return context

class SubjectManageView(LoginRequiredMixin, HODRequiredMixin, TemplateView):
    template_name = 'academic/admin/subject_manage.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['subjects'] = Subject.objects.select_related('department').all()
        return context

class DepartmentManageView(LoginRequiredMixin, AdminRequiredMixin, TemplateView):
    template_name = 'academic/admin/department_manage.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['departments'] = Department.objects.select_related('hod').all()
        return context

class SessionManageView(LoginRequiredMixin, AdminRequiredMixin, TemplateView):
    template_name = 'academic/admin/session_manage.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['sessions'] = AcademicSession.objects.prefetch_related('terms').all()
        context['current_session'] = AcademicSession.objects.filter(is_current=True).first()
        context['current_term'] = Term.objects.filter(is_active=True).first()
        return context