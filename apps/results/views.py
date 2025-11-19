from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from apps.academic.models import Class, Subject, AcademicSession, Term, ClassSubject
from apps.assessment.models import StudentEnrollment, SubjectAssessmentConfig
from apps.assessment.calculators import GradeCalculator

def is_staff(user):
    return user.is_staff or user.is_superuser

@login_required
@user_passes_test(is_staff)
def broadsheet_view(request, class_id):
    """
    The Master Sheet View.
    Displays a matrix: Rows = Students, Columns = Subjects.
    """
    current_class = get_object_or_404(Class, id=class_id)
    session = AcademicSession.objects.filter(current=True).first()
    term = Term.objects.filter(current=True).first()

    # 1. Get all Subjects for this class
    # We need to order them consistently for the table headers
    class_subjects = ClassSubject.objects.filter(class_ref=current_class).select_related('subject').order_by('subject__name')
    subjects = [cs.subject for cs in class_subjects]

    # 2. Get Assessment Configs for these subjects (to know weights)
    # Map subject_id -> config object
    configs = SubjectAssessmentConfig.objects.filter(
        academic_session=session,
        term=term,
        subject__in=subjects
    )
    config_map = {c.subject.id: c for c in configs}

    # 3. Get all Enrollments for this class
    # We prefetch related data to minimize DB hits
    enrollments = StudentEnrollment.objects.filter(
        class_enrolled=current_class,
        academic_session=session,
        term=term
    ).select_related('student', 'student__user', 'subject')

    # 4. Structure the Data
    # We need a dictionary: student_id -> { subject_id: total_score }
    broadsheet_data = {}
    students_list = [] # To maintain order

    for enrollment in enrollments:
        student = enrollment.student
        
        if student not in students_list:
            students_list.append(student)
            broadsheet_data[student.id] = {
                'student': student,
                'scores': {},
                'grand_total': 0,
                'average': 0
            }
        
        # Calculate Score for this specific subject
        config = config_map.get(enrollment.subject.id)
        if config:
            total_score = GradeCalculator.calculate_subject_total(enrollment, config)
        else:
            total_score = 0 # Or handle missing config error

        broadsheet_data[student.id]['scores'][enrollment.subject.id] = total_score
        broadsheet_data[student.id]['grand_total'] += total_score

    # 5. Finalize Averages
    num_subjects = len(subjects)
    if num_subjects > 0:
        for s_id, data in broadsheet_data.items():
            data['average'] = round(data['grand_total'] / num_subjects, 2)

    # Sort students by Average (Positioning)
    # We convert dict values to a list and sort
    sorted_results = sorted(broadsheet_data.values(), key=lambda x: x['average'], reverse=True)

    context = {
        'current_class': current_class,
        'session': session,
        'term': term,
        'subjects': subjects,
        'broadsheet': sorted_results,
    }
    return render(request, 'results/broadsheet.html', context)