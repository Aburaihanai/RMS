# apps/core/utils.py
class RolePermissions:
    """Utility class for role-based permissions"""
    
    @staticmethod
    def can_manage_users(role):
        return role in ['admin', 'hod', 'head_teacher']
    
    @staticmethod
    def can_manage_academic(role):
        return role in ['admin', 'hod', 'head_teacher']
    
    @staticmethod
    def can_input_grades(role):
        return role in ['teacher']
    
    @staticmethod
    def can_view_reports(role):
        return role in ['admin', 'hod', 'head_teacher', 'teacher', 'student', 'parent']
    
    @staticmethod
    def get_allowed_roles(permission_type):
        permission_map = {
            'manage_users': ['admin', 'hod', 'head_teacher'],
            'manage_academic': ['admin', 'hod', 'head_teacher'],
            'input_grades': ['teacher'],
            'view_all_results': ['admin', 'hod', 'head_teacher'],
            'view_own_results': ['student', 'parent'],
        }
        return permission_map.get(permission_type, [])

class EmailService:
    """Utility for sending emails to parents/students"""
    
    @staticmethod
    def send_welcome_email(user, password=None):
        # Placeholder for email sending logic
        # Will be implemented with actual email backend
        pass
    
    @staticmethod
    def send_result_notification(student, term):
        # Placeholder for result notification
        pass
    
    @staticmethod
    def send_password_reset(user, reset_link):
        # Placeholder for password reset
        pass

class BulkImportValidator:
    """Utility for validating bulk import data"""
    
    @staticmethod
    def validate_student_data(data):
        required_fields = ['first_name', 'last_name', 'admission_number', 'class_name']
        errors = []
        
        for field in required_fields:
            if field not in data or not data[field]:
                errors.append(f"Missing required field: {field}")
        
        return errors
    
    @staticmethod
    def validate_staff_data(data):
        required_fields = ['first_name', 'last_name', 'staff_id', 'role']
        errors = []
        
        for field in required_fields:
            if field not in data or not data[field]:
                errors.append(f"Missing required field: {field}")
        
        return errors