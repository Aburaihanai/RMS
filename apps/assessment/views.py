from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db import transaction

from apps.academic.models import Class, Subject, AcademicSession, Term
from apps.accounts.models import TeacherProfile
from .models import StudentEnrollment, AssessmentScore, AssessmentType, SubjectAssessmentConfig
from .forms import ScoreFormSet

from django.contrib.admin.views.decorators import staff_member_required
from .utils import auto_enroll_students


def is_teacher(user):
    return user.groups.filter(name='Teacher').exists() or user.is_superuser

@login_required
def teacher_dashboard(request):
    """Displays classes and subjects assigned to the teacher"""
    try:
        teacher = request.user.teacherprofile
    except TeacherProfile.DoesNotExist:
        # Fallback for admin testing
        teacher = None
    
    # Fetch current session (You need a utility for this in production)
    current_session = AcademicSession.objects.first() 
    current_term = Term.objects.first()

    # Find classes where this teacher is assigned
    # Assuming you have a ClassSubject model in 'academic' or similar logic
    # For now, we will query StudentEnrollments to find unique classes/subjects
    
    assigned_subjects = []
    if teacher:
        enrollments = StudentEnrollment.objects.filter(
            teacher=teacher, 
            academic_session=current_session
        ).values('class_enrolled__name', 'class_enrolled__id', 'subject__name', 'subject__id').distinct()
        assigned_subjects = enrollments

    context = {
        'assigned_subjects': assigned_subjects,
        'current_session': current_session,
        'current_term': current_term
    }
    return render(request, 'assessment/teacher/dashboard.html', context)

@login_required
def grade_entry_view(request, class_id, subject_id):
    """
    The main Grid View. 
    1. Select Assessment Type (Quiz, Exam).
    2. Render Grid of Students.
    """
    teacher = getattr(request.user, 'teacherprofile', None)
    cls = get_object_or_404(Class, id=class_id)
    subject = get_object_or_404(Subject, id=subject_id)
    
    # Filters
    current_session = AcademicSession.objects.first() # Replace with dynamic logic
    current_term = Term.objects.first()
    
    # Get Assessment Types
    assessment_types = AssessmentType.objects.filter(is_active=True)
    
    # Selected Assessment Type (Default to first or from GET param)
    selected_type_id = request.GET.get('assessment_type')
    selected_type = None
    if selected_type_id:
        selected_type = get_object_or_404(AssessmentType, id=selected_type_id)
    
    # Get Enrollments (Students)
    enrollments = StudentEnrollment.objects.filter(
        class_enrolled=cls,
        subject=subject,
        academic_session=current_session,
        term=current_term
    ).order_by('student__user__last_name')

    if request.method == 'POST' and selected_type:
        # Process the Grid Submission
        formset = ScoreFormSet(request.POST)
        if formset.is_valid():
            instances = formset.save(commit=False)
            for instance in instances:
                instance.recorded_by = request.user
                instance.save()
            messages.success(request, "Grades saved successfully!")
            return redirect(request.path + f"?assessment_type={selected_type.id}")
        else:
            messages.error(request, "Error saving grades. Please check inputs.")
    
    # Prepare Formset for GET request
    if selected_type:
        # Ensure Score objects exist for every student for this assessment type
        # This is crucial: we create blank records so the formset has something to render
        for enrollment in enrollments:
            AssessmentScore.objects.get_or_create(
                enrollment=enrollment,
                assessment_type=selected_type,
                defaults={
                    'score': 0.00,
                    'maximum_score': 20.00, # Should fetch from Config
                    'recorded_by': request.user
                }
            )
        
        queryset = AssessmentScore.objects.filter(
            enrollment__in=enrollments,
            assessment_type=selected_type
        )
        formset = ScoreFormSet(queryset=queryset)
    else:
        formset = None

    context = {
        'class_obj': cls,
        'subject': subject,
        'assessment_types': assessment_types,
        'selected_type': selected_type,
        'formset': formset,
        'students_count': enrollments.count()
    }
    return render(request, 'assessment/teacher/grade_entry.html', context)

@staff_member_required
def enrollment_setup_view(request):
    """
    Admin utility to run bulk enrollment.
    Accessible at /assessment/setup-enrollments/
    """
    # Get current session/term (You likely have a helper for this from Phase 1)
    current_session = AcademicSession.objects.filter(current=True).first()
    current_term = Term.objects.filter(current=True).first()
    
    if not current_session or not current_term:
        messages.error(request, "No active Session or Term defined.")
        return redirect('admin:index')

    if request.method == 'POST':
        # Run the utility
        count = auto_enroll_students(current_session, current_term)
        messages.success(request, f"Successfully generated {count} student enrollments for {current_session} - {current_term}.")
        return redirect('admin:index')

    context = {
        'current_session': current_session,
        'current_term': current_term
    }
    return render(request, 'assessment/admin/setup_enrollments.html', context)