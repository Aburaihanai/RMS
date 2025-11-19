from django.db import models
from apps.accounts.models import TeacherProfile, StudentProfile

class School(models.Model):
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=20, unique=True)
    address = models.TextField()
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    principal_name = models.CharField(max_length=100)
    established_year = models.IntegerField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'School'
        verbose_name_plural = 'Schools'

class AcademicSession(models.Model):
    name = models.CharField(max_length=100)  # e.g., "2024-2025"
    start_date = models.DateField()
    end_date = models.DateField()
    is_current = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Academic Session'
        verbose_name_plural = 'Academic Sessions'
        ordering = ['-start_date']

    def save(self, *args, **kwargs):
        if self.is_current:
            # Ensure only one current session
            AcademicSession.objects.filter(is_current=True).update(is_current=False)
        super().save(*args, **kwargs)

class Term(models.Model):
    academic_session = models.ForeignKey(AcademicSession, on_delete=models.CASCADE, related_name='terms')
    name = models.CharField(max_length=50)  # e.g., "First Term", "Second Term"
    start_date = models.DateField()
    end_date = models.DateField()
    is_active = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.academic_session.name}"

    class Meta:
        verbose_name = 'Term'
        verbose_name_plural = 'Terms'
        ordering = ['academic_session', 'start_date']

    def save(self, *args, **kwargs):
        if self.is_active:
            # Ensure only one active term
            Term.objects.filter(is_active=True).update(is_active=False)
        super().save(*args, **kwargs)

class Department(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)
    description = models.TextField(blank=True)
    hod = models.ForeignKey(TeacherProfile, on_delete=models.SET_NULL, null=True, blank=True, related_name='departments_headed')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.code})"

    class Meta:
        verbose_name = 'Department'
        verbose_name_plural = 'Departments'
        ordering = ['name']

class Class(models.Model):
    LEVEL_CHOICES = [
        ('primary', 'Primary'),
        ('secondary', 'Secondary'),
    ]
    
    name = models.CharField(max_length=50)  # e.g., "Primary 1", "JSS 1"
    level = models.CharField(max_length=10, choices=LEVEL_CHOICES)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, null=True, blank=True, related_name='classes')
    class_teacher = models.ForeignKey(TeacherProfile, on_delete=models.SET_NULL, null=True, blank=True, related_name='classes_taught')
    capacity = models.IntegerField(default=30)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Class'
        verbose_name_plural = 'Classes'
        ordering = ['level', 'name']

    def current_student_count(self):
        """Return the number of active students in this class for current session"""
        from django.db.models import Count
        
        current_session = AcademicSession.objects.filter(is_current=True).first()
        if not current_session:
            return 0
            
        return self.class_students.filter(
            is_active=True,
            academic_session=current_session
        ).count()

class Subject(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='subjects')
    description = models.TextField(blank=True)
    is_core = models.BooleanField(default=True)
    credits = models.IntegerField(default=1)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.code})"

    class Meta:
        verbose_name = 'Subject'
        verbose_name_plural = 'Subjects'
        ordering = ['name']

class ClassSubject(models.Model):
    class_info = models.ForeignKey(Class, on_delete=models.CASCADE, related_name='class_subjects')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='class_subjects')
    teacher = models.ForeignKey(TeacherProfile, on_delete=models.SET_NULL, null=True, blank=True, related_name='subjects_taught')
    is_compulsory = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.class_info.name} - {self.subject.name}"

    class Meta:
        verbose_name = 'Class Subject'
        verbose_name_plural = 'Class Subjects'
        unique_together = ('class_info', 'subject')

class ClassStudent(models.Model):
    """Model to track which students belong to which classes"""
    class_info = models.ForeignKey(Class, on_delete=models.CASCADE, related_name='class_students')
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='student_classes')
    academic_session = models.ForeignKey(AcademicSession, on_delete=models.CASCADE)
    date_enrolled = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.student.user.get_full_name()} - {self.class_info.name}"

    class Meta:
        verbose_name = 'Class Student'
        verbose_name_plural = 'Class Students'
        unique_together = ('class_info', 'student', 'academic_session')