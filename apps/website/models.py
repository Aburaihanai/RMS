from django.db import models
from ckeditor.fields import RichTextField
from ckeditor_uploader.fields import RichTextUploadingField
from django.utils import timezone

class WebsiteSettings(models.Model):
    school_name = models.CharField(max_length=200, default="Our School")
    primary_color = models.CharField(max_length=7, default='#3498db')
    secondary_color = models.CharField(max_length=7, default='#2c3e50')
    logo = models.ImageField(upload_to='website/logo/', null=True, blank=True)
    favicon = models.ImageField(upload_to='website/favicon/', null=True, blank=True)
    about_text = RichTextField(default='Welcome to our school management system.')
    contact_email = models.EmailField(default='contact@school.edu')
    contact_phone = models.CharField(max_length=20, default='+1 234 567 8900')
    address = models.TextField(default='123 School Street, City, State')
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Website Settings"
        verbose_name_plural = "Website Settings"

    def __str__(self):
        return "Website Settings"

class CarouselSlide(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='website/carousel/')
    button_text = models.CharField(max_length=50, default='Learn More')
    button_link = models.CharField(max_length=200, default='#')
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'created_at']

    def __str__(self):
        return self.title

class Gallery(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Galleries"

    def __str__(self):
        return self.name

class GalleryImage(models.Model):
    gallery = models.ForeignKey(Gallery, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='website/gallery/')
    caption = models.CharField(max_length=200, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"Image in {self.gallery.name}"

# NEW MODELS FOR PHASE 0.2
class PageContent(models.Model):
    PAGE_CHOICES = [
        ('about', 'About Page'),
        ('contact', 'Contact Page'),
        ('home_features', 'Home Features Section'),
        ('footer', 'Footer Content'),
    ]
    page = models.CharField(max_length=50, choices=PAGE_CHOICES)
    title = models.CharField(max_length=200)
    content = RichTextUploadingField()
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['page', 'order']
        verbose_name = "Page Content"
        verbose_name_plural = "Page Contents"

    def __str__(self):
        return f"{self.get_page_display()} - {self.title}"

class Announcement(models.Model):
    title = models.CharField(max_length=200)
    content = RichTextField()
    is_active = models.BooleanField(default=True)
    start_date = models.DateField()
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-start_date', '-created_at']

    def __str__(self):
        return self.title

    @property
    def is_current(self):
        today = timezone.now().date()
        return self.start_date <= today <= self.end_date and self.is_active

class ContentVersion(models.Model):
    page_content = models.ForeignKey(PageContent, on_delete=models.CASCADE, related_name='versions')
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    version_number = models.IntegerField(default=1)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Version {self.version_number} of {self.page_content.title}"