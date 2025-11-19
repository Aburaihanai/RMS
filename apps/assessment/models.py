# apps/assessment/models.py
from django.db import models

# Placeholder for assessment models
# Will be implemented in Phase 2
class AssessmentType(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    weight = models.DecimalField(max_digits=5, decimal_places=2, default=0.0)
    
    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Assessment Type'
        verbose_name_plural = 'Assessment Types'