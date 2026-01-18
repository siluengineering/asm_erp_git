
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden


@login_required
def leave_apply(request):
    # For now, we will just return a simple render to test the connection
    return render(request, 'leave/leave_apply.html')

@login_required
def leave_approval(request):
    # For now, we will just return a simple render to test the connection
    return render(request, 'leave/leave_approval.html')

@login_required
def leave_archieve(request):
    # For now, we will just return a simple render to test the connection
    return render(request, 'leave/leave_archieve.html')



