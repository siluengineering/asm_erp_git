from django.urls import path
from . import views

urlpatterns = [
    # This 'name' must match the 'URL Name' you typed in Django Admin Nav Links
    path('attendance/', views.attendance_record, name='attendance_record'), 

    
]