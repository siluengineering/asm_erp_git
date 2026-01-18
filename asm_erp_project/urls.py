"""
URL configuration for asm_erp_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from core import views as core_views # We will create a dashboard view here

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Login/Logout URLs
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    # Your Main Dashboard (The MD will land here)
    path('', core_views.dashboard, name='dashboard'),
    
    # Other Module URLs
    path('medical/', include('medical.urls')),
    path('employees/', include('employees.urls')),
    path('ltc/', include('ltc.urls')),
    path('leave/', include('leave.urls')),
    path('payroll/', include('payroll.urls')),
]
