from django.db import models
from django.conf import settings

class Attendance(models.Model):
    employee = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    date = models.DateField()
    check_in = models.TimeField(null=True, blank=True)
    check_out = models.TimeField(null=True, blank=True)
    status = models.CharField(max_length=10, default='Present') # Present, Absent, Holiday

    class Meta:
        # Crucial for 40,000 employees: prevents double entries for the same day
        unique_together = ('employee', 'date')
        # Indexing for fast "Month View" queries
        indexes = [
            models.Index(fields=['employee', 'date']),
        ]

    def __str__(self):
        return f"{self.employee.employee_id} - {self.date}"
from django.db import models
from django.conf import settings

class LeaveRequest(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Recommended', 'Recommended'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]
    
    employee = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    leave_type = models.CharField(max_length=50) # Casual, Sick, Earned
    start_date = models.DateField()
    end_date = models.DateField()
    reason = models.TextField()
    
    # Track the Workflow
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    
    # These are captured from the Employee's profile at the time of application
    assigned_recommender = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        related_name='leaves_to_recommend', 
        on_delete=models.CASCADE
    )
    assigned_approver = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        related_name='leaves_to_approve', 
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(auto_now_add=True)