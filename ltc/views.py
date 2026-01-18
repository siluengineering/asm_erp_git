from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def applyadv_ltc(request):
    # For now, we will just return a simple render to test the connection
    return render(request, 'ltc/applyadv_ltc.html')

@login_required
def auditadv_ltc(request):
    # For now, we will just return a simple render to test the connection
    return render(request, 'ltc/auditadv_ltc.html')

@login_required
def applyclm_ltc(request):
    # For now, we will just return a simple render to test the connection
    return render(request, 'ltc/applyclm_ltc.html')

@login_required
def auditclm_ltc(request):
    # For now, we will just return a simple render to test the connection
    return render(request, 'ltc/auditclm_ltc.html')