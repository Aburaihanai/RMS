from django.urls import path
from . import views

app_name = 'results'

urlpatterns = [
    path('broadsheet/<int:class_id>/', views.broadsheet_view, name='broadsheet'),
]