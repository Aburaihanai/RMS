from django import forms
from django.forms import modelformset_factory
from .models import AssessmentScore, AssessmentType

class AssessmentScoreForm(forms.ModelForm):
    """Individual score entry form used in the bulk grid"""
    class Meta:
        model = AssessmentScore
        fields = ['score', 'maximum_score', 'enrollment', 'assessment_type']
        widgets = {
            'score': forms.NumberInput(attrs={
                'class': 'form-control score-input', 
                'step': '0.01', 
                'min': '0'
            }),
            'maximum_score': forms.HiddenInput(),
            'enrollment': forms.HiddenInput(),
            'assessment_type': forms.HiddenInput(),
        }

    def clean(self):
        cleaned_data = super().clean()
        score = cleaned_data.get('score')
        maximum_score = cleaned_data.get('maximum_score')

        if score and maximum_score and score > maximum_score:
            self.add_error('score', f"Score cannot exceed {maximum_score}")
        return cleaned_data

# Factory to create a list of forms (Grid)
ScoreFormSet = modelformset_factory(
    AssessmentScore,
    form=AssessmentScoreForm,
    extra=0,  # No empty rows, only existing students
    can_delete=False
)