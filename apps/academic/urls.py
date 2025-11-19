# apps/academic/urls.py
from django.urls import path
from . import views

app_name = 'academic'

urlpatterns = [
    path('setup/', views.SetupWizardView.as_view(), name='setup_wizard'),
    path('school/manage/', views.SchoolManageView.as_view(), name='school_manage'),
    path('classes/manage/', views.ClassManageView.as_view(), name='class_manage'),
    path('subjects/manage/', views.SubjectManageView.as_view(), name='subject_manage'),
    path('departments/manage/', views.DepartmentManageView.as_view(), name='department_manage'),
    path('sessions/manage/', views.SessionManageView.as_view(), name='session_manage'),
]