from django.urls import path
from . import views
from .cms_views import cms_dashboard

app_name = 'website'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('galleries/', views.all_galleries, name='all_galleries'),
    path('gallery/<int:gallery_id>/', views.gallery_detail, name='gallery_detail'),
    path('announcements/', views.announcements_list, name='announcements_list'),
    path('contact/submit/', views.contact_form_submit, name='contact_form_submit'),
    
    # Admin CMS URLs
    path('admin/dashboard/', cms_dashboard, name='cms_dashboard'),
]