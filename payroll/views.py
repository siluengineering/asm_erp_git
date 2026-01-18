from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def attendance_record(request):
    # For now, we will just return a simple render to test the connection
    return render(request, 'payroll/attendance_record.html')
