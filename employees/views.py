from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def personal_details(request):
    # For now, we will just return a simple render to test the connection
    return render(request, 'employee/Personal_details.html')

@login_required
def qualification_details(request):
    # For now, we will just return a simple render to test the connection
    return render(request, 'employee/Qualification_details.html')

@login_required
def family_details(request):
    # For now, we will just return a simple render to test the connection
    return render(request, 'employee/Family_details.html')

@login_required
def communication_details(request):
    # For now, we will just return a simple render to test the connection
    return render(request, 'employee/Communication_details.html')