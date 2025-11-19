from django.urls import path
from . import views

app_name = 'assessment'

urlpatterns = [
    path('dashboard/', views.teacher_dashboard, name='dashboard'),
    path('grade-entry/<int:class_id>/<int:subject_id>/', views.grade_entry_view, name='grade_entry'),
    path('setup-enrollments/', views.enrollment_setup_view, name='setup_enrollments'),
]