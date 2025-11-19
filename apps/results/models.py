# apps/results/models.py
from django.db import models

# Placeholder for results models
# Will be implemented in Phase 2
class ResultSetup(models.Model):
    name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=False)
    
    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Result Setup'
        verbose_name_plural = 'Result Setups'