from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def apply_medical(request):
    # For now, we will just return a simple render to test the connection
    return render(request, 'medical/apply_medical.html')

@login_required
def audit_medical(request):
    # For now, we will just return a simple render to test the connection
    return render(request, 'medical/medical_audit.html')