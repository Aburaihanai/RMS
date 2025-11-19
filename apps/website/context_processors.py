from .models import WebsiteSettings

def website_settings(request):
    try:
        settings = WebsiteSettings.objects.first()
        if not settings:
            settings = WebsiteSettings.objects.create()
    except:
        settings = None
    
    return {
        'website_settings': settings
    }