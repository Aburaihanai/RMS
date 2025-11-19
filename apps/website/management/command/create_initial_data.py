from django.core.management.base import BaseCommand
from django.utils import timezone
from apps.website.models import (
    WebsiteSettings, PageContent, Announcement, 
    CarouselSlide, Gallery, GalleryImage
)
from apps.accounts.models import User
from datetime import timedelta

class Command(BaseCommand):
    help = 'Create sample data for Phase 0.2'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data for Phase 0.2...')
        
        # Create website settings if not exists
        settings, created = WebsiteSettings.objects.get_or_create(
            id=1,
            defaults={
                'school_name': 'Excel Academy',
                'primary_color': '#3498db',
                'secondary_color': '#2c3e50',
                'about_text': 'Welcome to Excel Academy - where we nurture young minds for a brighter future.',
                'contact_email': 'info@excelacademy.edu',
                'contact_phone': '+1 (555) 123-4567',
                'address': '123 Education Street, Learning City, LC 12345'
            }
        )
        
        if created:
            self.stdout.write(self.style.SUCCESS('Created website settings'))
        
        # Create sample page content
        page_contents = [
            {
                'page': 'about',
                'title': 'Our Mission',
                'content': '''
                    <h3>Excellence in Education</h3>
                    <p>At Excel Academy, our mission is to provide a nurturing environment where students can achieve their full potential through innovative teaching methods and comprehensive support systems.</p>
                    <ul>
                        <li>Quality education for all students</li>
                        <li>Safe and inclusive learning environment</li>
                        <li>Modern facilities and technology</li>
                        <li>Experienced and dedicated faculty</li>
                    </ul>
                ''',
                'order': 1
            },
            {
                'page': 'about',
                'title': 'Our History',
                'content': '''
                    <h3>25 Years of Excellence</h3>
                    <p>Founded in 1999, Excel Academy has been at the forefront of educational innovation for over two decades. We started as a small community school and have grown into a comprehensive educational institution serving over 1,500 students.</p>
                    <p>Our commitment to excellence has earned us numerous awards and recognition at both state and national levels.</p>
                ''',
                'order': 2
            },
            {
                'page': 'home_features',
                'title': 'Academic Excellence',
                'content': '''
                    <p>Our curriculum is designed to challenge students while providing the support they need to succeed. We offer advanced placement courses and specialized programs.</p>
                ''',
                'order': 1
            }
        ]
        
        for content_data in page_contents:
            content, created = PageContent.objects.get_or_create(
                page=content_data['page'],
                title=content_data['title'],
                defaults=content_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created page content: {content.title}'))
        
        # Create sample announcements
        today = timezone.now().date()
        announcements = [
            {
                'title': 'School Opening Ceremony',
                'content': 'Join us for the annual school opening ceremony on September 1st. All parents and students are welcome!',
                'start_date': today,
                'end_date': today + timedelta(days=7),
                'is_active': True
            },
            {
                'title': 'Parent-Teacher Meetings',
                'content': 'Schedule your parent-teacher meetings for the first term. Book your slot through the online portal.',
                'start_date': today + timedelta(days=3),
                'end_date': today + timedelta(days=14),
                'is_active': True
            }
        ]
        
        for announcement_data in announcements:
            announcement, created = Announcement.objects.get_or_create(
                title=announcement_data['title'],
                defaults=announcement_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created announcement: {announcement.title}'))
        
        # Create sample admin user if not exists
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin',
                email='admin@excelacademy.edu',
                password='admin123',
                role='admin',
                is_verified=True,
                must_change_password=False
            )
            self.stdout.write(self.style.SUCCESS('Created admin user (username: admin, password: admin123)'))
        
        self.stdout.write(self.style.SUCCESS('Sample data creation completed!'))