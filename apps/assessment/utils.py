from apps.academic.models import ClassStudent, ClassSubject, AcademicSession, Term
from .models import StudentEnrollment

def auto_enroll_students(session, term, specific_class=None):
    """
    Automatically generates StudentEnrollment records.
    
    Logic:
    1. Find all students active in a class (ClassStudent).
    2. Find all subjects assigned to that class (ClassSubject).
    3. Create an Enrollment for every Student-Subject pair.
    """
    
    # 1. Filter Classes
    # If a specific class is provided, use it; otherwise do all classes
    if specific_class:
        classes_to_process = [specific_class]
    else:
        # Get all classes that have students
        # (Assuming Class model has a way to get all instances)
        from apps.academic.models import Class
        classes_to_process = Class.objects.all()

    enrollment_count = 0

    for class_obj in classes_to_process:
        # Get Students in this class for this session
        # Adjust field names based on your Phase 1 ClassStudent model
        class_students = ClassStudent.objects.filter(
            class_ref=class_obj, # Ensure this matches your field name (e.g., 'class_assigned' or 'class_ref')
            academic_session=session
        )
        
        # Get Subjects for this class
        class_subjects = ClassSubject.objects.filter(
            class_ref=class_obj # Ensure this matches your field name
        )

        print(f"Processing Class: {class_obj.name} - {class_students.count()} Students, {class_subjects.count()} Subjects")

        for c_student in class_students:
            for c_subject in class_subjects:
                # Create Enrollment
                enrollment, created = StudentEnrollment.objects.get_or_create(
                    student=c_student.student,
                    subject=c_subject.subject,
                    class_enrolled=class_obj,
                    academic_session=session,
                    term=term,
                    defaults={
                        'teacher': c_subject.teacher, # Inherit teacher from subject assignment
                        'is_active': True
                    }
                )
                if created:
                    enrollment_count += 1

    return enrollment_count