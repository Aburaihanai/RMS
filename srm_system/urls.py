from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('ckeditor/', include('ckeditor_uploader.urls')),
    path('', include('apps.website.urls')),
    path('accounts/', include('apps.accounts.urls')),
    path('academic/', include('apps.academic.urls', namespace='academic')),
    #path('assessment/', include('apps.assessment.urls', namespace='assessment')),
    #path('results/', include('apps.results.urls', namespace='results')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)