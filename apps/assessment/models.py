from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
from apps.academic.models import Subject, AcademicSession, Term, Class
from apps.accounts.models import StudentProfile, TeacherProfile, CustomUser

class AssessmentType(models.Model):
    """Master model for all assessment types (Quiz, Project, Exam, etc.)"""
    CATEGORY_CHOICES = [
        ('ca1', 'First Continuous Assessment'),
        ('ca2', 'Second Continuous Assessment'), 
        ('exam', 'Examination'),
        ('skill', 'Skills Assessment')
    ]

    name = models.CharField(max_length=100)  # e.g., "CA1-Quiz"
    code = models.CharField(max_length=20, unique=True, default='BST1')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='ca1')
    default_weight = models.FloatField(default=0.0)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.get_category_display()})"

class GradingSystem(models.Model):
    """Configurable grading scales"""
    name = models.CharField(max_length=100)  # e.g., "Secondary Grading"
    # Structure: [{"min": 70, "max": 100, "grade": "A", "points": 5.0, "remark": "Excellent"}]
    grade_scale = models.JSONField(default=list) 
    is_default = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class SubjectAssessmentConfig(models.Model):
    """Subject-specific assessment configuration per term"""
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    academic_session = models.ForeignKey(AcademicSession, on_delete=models.CASCADE)
    term = models.ForeignKey(Term, on_delete=models.CASCADE)
    
    # Weightage configuration
    ca1_weight = models.FloatField(default=20.0)
    ca2_weight = models.FloatField(default=20.0)
    exam_weight = models.FloatField(default=60.0)
    
    grading_system = models.ForeignKey(GradingSystem, on_delete=models.PROTECT)
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ['subject', 'academic_session', 'term']

    def clean(self):
        total = self.ca1_weight + self.ca2_weight + self.exam_weight
        if total != 100.0:
            raise ValidationError(f"Total weight must be 100%. Current total: {total}%")

    def __str__(self):
        return f"{self.subject.name} Config - {self.academic_session}"

class StudentEnrollment(models.Model):
    """
    The pivot table. 
    Links a Student to a Subject within a specific Class/Session/Term.
    """
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='enrollments')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    class_enrolled = models.ForeignKey(Class, on_delete=models.CASCADE)
    academic_session = models.ForeignKey(AcademicSession, on_delete=models.CASCADE)
    term = models.ForeignKey(Term, on_delete=models.CASCADE)
    teacher = models.ForeignKey(TeacherProfile, on_delete=models.SET_NULL, null=True, blank=True)
    enrollment_date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ['student', 'subject', 'academic_session', 'term']

    def __str__(self):
        return f"{self.student} - {self.subject} ({self.class_enrolled})"

class AssessmentScore(models.Model):
    """Core model for storing actual scores"""
    enrollment = models.ForeignKey(StudentEnrollment, on_delete=models.CASCADE, related_name='scores')
    assessment_type = models.ForeignKey(AssessmentType, on_delete=models.PROTECT)
    
    score = models.DecimalField(max_digits=5, decimal_places=2) # e.g., 15.50
    maximum_score = models.DecimalField(max_digits=5, decimal_places=2, default=20.0)
    percentage = models.DecimalField(max_digits=5, decimal_places=2, editable=False)
    
    recorded_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True)
    recorded_date = models.DateTimeField(auto_now_add=True)
    
    is_submitted = models.BooleanField(default=False)
    submission_date = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ['enrollment', 'assessment_type']

    def save(self, *args, **kwargs):
        # Calculate percentage automatically
        if self.maximum_score > 0:
            self.percentage = (float(self.score) / float(self.maximum_score)) * 100
        else:
            self.percentage = 0.0
        super().save(*args, **kwargs)

    def clean(self):
        if self.score > self.maximum_score:
            raise ValidationError(f"Score ({self.score}) cannot exceed maximum score ({self.maximum_score})")

class SkillsAssessment(models.Model):
    """Non-academic assessment (Psychomotor/Affective)"""
    SKILL_CATEGORIES = [
        ('cognitive', 'Cognitive Skills'),
        ('affective', 'Affective Skills'), 
        ('psychomotor', 'Psychomotor Skills')
    ]
    
    RATING_SCALE = [
        (5, 'Excellent'),
        (4, 'Very Good'),
        (3, 'Good'),
        (2, 'Fair'),
        (1, 'Needs Improvement')
    ]
    
    enrollment = models.ForeignKey(StudentEnrollment, on_delete=models.CASCADE, related_name='skills')
    skill_name = models.CharField(max_length=100)
    skill_category = models.CharField(max_length=20, choices=SKILL_CATEGORIES)
    rating = models.IntegerField(choices=RATING_SCALE)
    comments = models.TextField(blank=True)
    
    assessed_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True)
    assessed_date = models.DateTimeField(auto_now_add=True)