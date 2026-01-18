import calendar
from datetime import datetime
from django.shortcuts import render
from .models import Attendance

def attendance_monthly_view(request):
    # Get current year and month or from GET parameters
    today = datetime.today()
    year = int(request.GET.get('year', today.year))
    month = int(request.GET.get('month', today.month))
    
    # Calculate days in the month
    num_days = calendar.monthrange(year, month)[1]
    days = [datetime(year, month, d).date() for d in range(1, num_days + 1)]
    
    # Fetch all records for the user for this month in ONE query
    records = Attendance.objects.filter(
        employee=request.user, 
        date__year=year, 
        date__month=month
    ).values('date', 'check_in', 'check_out', 'status')
    
    # Convert queryset to a dictionary for fast lookup in the template
    attendance_dict = {r['date']: r for r in records}
    
    context = {
        'days': days,
        'attendance_dict': attendance_dict,
        'month_name': calendar.month_name[month],
        'year': year
    }
    return render(request, 'operations/attendance.html', context)
from django.shortcuts import render, redirect, get_object_or_404
from .models import LeaveRequest

# 1. Employee Applies
def apply_leave(request):
    if request.method == 'POST':
        # Logic to save leave and auto-assign recommender/approver
        LeaveRequest.objects.create(
            employee=request.user,
            leave_type=request.POST['type'],
            start_date=request.POST['start'],
            end_date=request.POST['end'],
            assigned_recommender=request.user.recommender, # From our Hierarchy
            assigned_approver=request.user.approver        # From our Hierarchy
        )
        return redirect('leave_status')
    return render(request, 'operations/leave_apply.html')

# 2. Recommender (SM/DM) View
def recommend_leave(request):
    # Only show leaves where the logged-in user is the assigned recommender
    pending_recommendations = LeaveRequest.objects.filter(
        assigned_recommender=request.user, 
        status='Pending'
    )
    return render(request, 'operations/recommend_list.html', {'leaves': pending_recommendations})

# 3. Approver (MD/SM) View
def approve_leave(request):
    # Only show leaves that have been RECOMMENDED and the user is the approver
    pending_approvals = LeaveRequest.objects.filter(
        assigned_approver=request.user, 
        status='Recommended'
    )
    return render(request, 'operations/approve_list.html', {'leaves': pending_approvals})
from django.contrib.auth.decorators import login_required
from .models import LeaveRequest

@login_required
def process_recommendation(request, leave_id):
    leave = get_object_or_404(LeaveRequest, id=leave_id, assigned_recommender=request.user)
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'recommend':
            leave.status = 'Recommended'
        elif action == 'reject':
            leave.status = 'Rejected'
        leave.save()
    return redirect('recommend_list')

@login_required
def process_approval(request, leave_id):
    leave = get_object_or_404(LeaveRequest, id=leave_id, assigned_approver=request.user)
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'approve':
            leave.status = 'Approved'
        elif action == 'reject':
            leave.status = 'Rejected'
        leave.save()
    return redirect('approve_list')