from django.urls import path
from . import views

urlpatterns = [
    # This 'name' must match the 'URL Name' you typed in Django Admin Nav Links
    path('personal/', views.personal_details, name='personal_details'), 
    path('qualification/', views.qualification_details, name='qualification_details'), 
    path('family/', views.family_details, name='family_details'), 
    path('communication/', views.communication_details, name='communication_details'), 

]