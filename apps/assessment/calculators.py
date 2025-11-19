from .models import AssessmentScore

class GradeCalculator:
    """Handles all grade calculations and transformations"""
    
    @staticmethod
    def calculate_percentage(score, max_score):
        if max_score == 0:
            return 0.0
        return (score / max_score) * 100
    
    @staticmethod
    def calculate_subject_total(enrollment, assessment_config):
        """
        Calculate weighted total score for a subject based on configuration.
        Returns: float (0.00 to 100.00)
        """
        if not assessment_config:
            return 0.0

        # 1. CA1 Calculation
        # We sum the percentages of all CA1 activities, then normalize to the CA1 weight
        ca1_scores = AssessmentScore.objects.filter(
            enrollment=enrollment,
            assessment_type__category='ca1',
            # is_submitted=True # Uncomment if you only want to count submitted scores
        )
        
        # Logic: Average of CA1s or Sum? 
        # Usually, if you have Quiz (10 marks) and Test (10 marks), you sum them to get 20.
        # We will sum the raw scores, verify against max, then apply weight.
        
        # Simplified Approach: We trust the Config weights.
        # CA1 Total Score / CA1 Total Max * Config Weight
        
        ca1_total_score = sum(s.score for s in ca1_scores)
        ca1_total_max = sum(s.maximum_score for s in ca1_scores)
        
        ca1_final = 0
        if ca1_total_max > 0:
            ca1_final = (float(ca1_total_score) / float(ca1_total_max)) * assessment_config.ca1_weight

        # 2. CA2 Calculation
        ca2_scores = AssessmentScore.objects.filter(
            enrollment=enrollment,
            assessment_type__category='ca2',
        )
        ca2_total_score = sum(s.score for s in ca2_scores)
        ca2_total_max = sum(s.maximum_score for s in ca2_scores)
        
        ca2_final = 0
        if ca2_total_max > 0:
            ca2_final = (float(ca2_total_score) / float(ca2_total_max)) * assessment_config.ca2_weight

        # 3. Exam Calculation
        exam_score_obj = AssessmentScore.objects.filter(
            enrollment=enrollment,
            assessment_type__category='exam',
        ).first()
        
        exam_final = 0
        if exam_score_obj and exam_score_obj.maximum_score > 0:
            exam_final = (float(exam_score_obj.score) / float(exam_score_obj.maximum_score)) * assessment_config.exam_weight
        
        final_score = ca1_final + ca2_final + exam_final
        
        return round(final_score, 2)
    
    @staticmethod
    def get_grade_from_score(score, grading_system):
        """Convert numerical score to letter grade"""
        if not grading_system:
            return 'N/A', 0.0, ''
            
        # Sort scale by min value descending to match highest range first
        scale = sorted(grading_system.grade_scale, key=lambda x: x['min'], reverse=True)
        
        for grade_range in scale:
            if float(grade_range['min']) <= score <= float(grade_range['max']):
                return grade_range['grade'], grade_range.get('points', 0.0), grade_range.get('remark', '')
                
        return 'F', 0.0, 'Fail'