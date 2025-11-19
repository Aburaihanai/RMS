from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Count
from .models import CarouselSlide, Gallery, GalleryImage, Announcement, PageContent

@staff_member_required
def cms_dashboard(request):
    """
    Custom CMS Dashboard for staff users
    """
    # Statistics
    total_slides = CarouselSlide.objects.count()
    active_slides = CarouselSlide.objects.filter(is_active=True).count()
    total_galleries = Gallery.objects.count()
    total_images = GalleryImage.objects.count()
    active_announcements = Announcement.objects.filter(is_active=True).count()
    
    # Recent activity
    recent_slides = CarouselSlide.objects.order_by('-created_at')[:5]
    recent_announcements = Announcement.objects.order_by('-created_at')[:5]
    recent_content = PageContent.objects.order_by('-updated_at')[:5]
    
    # Storage info (simplified)
    total_storage = total_images * 2  # Approximate MB
    
    context = {
        'title': 'CMS Dashboard',
        'total_slides': total_slides,
        'active_slides': active_slides,
        'total_galleries': total_galleries,
        'total_images': total_images,
        'active_announcements': active_announcements,
        'total_storage': total_storage,
        'recent_slides': recent_slides,
        'recent_announcements': recent_announcements,
        'recent_content': recent_content,
    }
    
    return render(request, 'website/admin/cms_dashboard.html', context)