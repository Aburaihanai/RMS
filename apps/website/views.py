from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from django.db.models import Count
from .models import CarouselSlide, Gallery, PageContent, Announcement

def home(request):
    # Get active carousel slides with image validation
    carousel_slides = CarouselSlide.objects.filter(
        is_active=True
    ).order_by('order')
    
    # Filter out slides without images
    valid_carousel_slides = []
    for slide in carousel_slides:
        try:
            if slide.image and slide.image.url:
                valid_carousel_slides.append(slide)
        except ValueError:
            # Skip slides with missing image files
            continue
    
    galleries = Gallery.objects.filter(is_active=True)[:3]
    
    # Get current announcements (active and within date range)
    today = timezone.now().date()
    announcements = Announcement.objects.filter(
        is_active=True,
        start_date__lte=today,
        end_date__gte=today
    ).order_by('-start_date')[:5]
    
    features_content = PageContent.objects.filter(page='home_features', is_active=True).order_by('order')
    
    context = {
        'carousel_slides': valid_carousel_slides,
        'galleries': galleries,
        'announcements': announcements,
        'features_content': features_content,
    }
    return render(request, 'website/home.html', context)

def about(request):
    about_content = PageContent.objects.filter(page='about', is_active=True).order_by('order')
    context = {
        'about_content': about_content,
    }
    return render(request, 'website/about.html', context)

def contact(request):
    contact_content = PageContent.objects.filter(page='contact', is_active=True).first()
    context = {
        'contact_content': contact_content,
    }
    return render(request, 'website/contact.html', context)

def gallery_detail(request, gallery_id):
    gallery = get_object_or_404(Gallery, id=gallery_id, is_active=True)
    images = gallery.images.all()
    
    context = {
        'gallery': gallery,
        'images': images,
    }
    return render(request, 'website/gallery_detail.html', context)

def all_galleries(request):
    galleries = Gallery.objects.filter(is_active=True).annotate(
        image_count=Count('images')
    )
    
    context = {
        'galleries': galleries,
    }
    return render(request, 'website/all_galleries.html', context)

@require_POST
def contact_form_submit(request):
    name = request.POST.get('name')
    email = request.POST.get('email')
    subject = request.POST.get('subject')
    message = request.POST.get('message')
    
    # Basic validation
    if not all([name, email, subject, message]):
        return JsonResponse({'success': False, 'error': 'All fields are required.'})
    
    # Send email (configure email settings in production)
    try:
        send_mail(
            f"Contact Form: {subject}",
            f"From: {name} ({email})\n\n{message}",
            email,
            [settings.DEFAULT_FROM_EMAIL],
            fail_silently=False,
        )
        return JsonResponse({'success': True, 'message': 'Your message has been sent successfully!'})
    except Exception as e:
        return JsonResponse({'success': False, 'error': 'Failed to send message. Please try again.'})

def announcements_list(request):
    today = timezone.now().date()
    announcements = Announcement.objects.filter(
        is_active=True,
        start_date__lte=today,
        end_date__gte=today
    ).order_by('-start_date')
    
    context = {
        'announcements': announcements,
    }
    return render(request, 'website/announcements_list.html', context)