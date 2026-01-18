from django.db import models
from django.contrib.auth.models import AbstractUser

class Department(models.Model):
    """
    Departmental System: Accounts, HR, Production, etc.
    """
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name

class Role(models.Model):
    """
    Dynamic Role System: MD, SM, DM, AM, EMPLOYEE
    """
    name = models.CharField(max_length=50, unique=True)
    parent_role = models.ForeignKey(
        'self', 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='sub_roles'
    )
    rank = models.PositiveIntegerField(default=100)

    class Meta:
        ordering = ['rank']

    def __str__(self):
        return self.name

class Employee(AbstractUser):
    """
    ASM WEB TECH SERVICES - Custom Employee Model
    Handles 40,000 employees with Department and Role assignments.
    """
    employee_id = models.CharField(max_length=20, unique=True)
    role = models.ForeignKey(Role, on_delete=models.PROTECT, null=True)
    
    # NEW FIELD: Links the employee to their specific department
    department = models.ForeignKey(
        Department, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='employees'
    )
    
    recommender = models.ForeignKey(
        'self', 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='staff_to_recommend'
    )
    approver = models.ForeignKey(
        'self', 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='staff_to_approve'
    )

    class Meta:
        indexes = [
            models.Index(fields=['employee_id']),
        ]

    def __str__(self):
        return f"{self.employee_id} - {self.get_full_name()}"
    
class NavLink(models.Model):
    title = models.CharField(max_length=100)
    url_name = models.CharField(max_length=100)
    icon_image_name = models.CharField(
        max_length=100, 
        null=True, 
        blank=True
    )
    parent = models.ForeignKey(
        'self', 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True, 
        related_name='children'
    )
    
    # Access Control: Both Role AND Department must match
    permitted_roles = models.ManyToManyField(Role)
    
    # NEW FIELD: Controls which departments can see this link
    permitted_departments = models.ManyToManyField(
        Department, 
        blank=True,
        help_text="Leave empty if the link should be visible to all departments"
    )

    def __str__(self):
        return self.title