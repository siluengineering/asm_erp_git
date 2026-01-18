from django.urls import path
from . import views

urlpatterns = [
    # This 'name' must match the 'URL Name' you typed in Django Admin Nav Links
    path('applyadv/', views.applyadv_ltc, name='applyadv_ltc'), 
    path('auditadv/', views.auditadv_ltc, name='auditadv_ltc'), 
    path('applyclm/', views.applyclm_ltc, name='applyclm_ltc'), 
    path('auditclm/', views.auditclm_ltc, name='auditclm_ltc'), 

]