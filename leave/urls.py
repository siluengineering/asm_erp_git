from django.urls import path
from . import views

urlpatterns = [
    # This 'name' must match the 'URL Name' you typed in Django Admin Nav Links
    path('leave-apply/', views.leave_apply, name='leave_apply'), 
    path('leave-approval/', views.leave_approval, name='leave_approval'), 
    path('leave-archieve/', views.leave_archieve, name='leave_archieve'), 
    

]