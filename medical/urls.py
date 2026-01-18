from django.urls import path
from . import views

urlpatterns = [
    # This 'name' must match the 'URL Name' you typed in Django Admin Nav Links
    path('apply/', views.apply_medical, name='apply_medical'), 
    path('audit/', views.audit_medical, name='audit_medical'), 
    
]