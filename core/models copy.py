from django.db import models
from django.contrib.auth.models import AbstractUser

class Role(models.Model):
    """
    Dynamic Role System: MD, SM, DM, AM, EMPLOYEE
    Add more in the future via Admin Panel without code changes.
    """
    name = models.CharField(max_length=50, unique=True)
    # Self-referencing foreign key for recursion
    parent_role = models.ForeignKey(
        'self', 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='sub_roles'
    )
    # Hierarchy level (e.g., MD=1, SM=2, DM=3...)
    rank = models.PositiveIntegerField(default=100)

    class Meta:
        ordering = ['rank']

    def __str__(self):
        return self.name

class Employee(AbstractUser):
    """
    ASM WEB TECH SERVICES - Custom Employee Model
    Handles 40,000 employees with optimized indexing.
    """
    employee_id = models.CharField(max_length=20, unique=True)
    role = models.ForeignKey(Role, on_delete=models.PROTECT, null=True)
    
    # Hierarchy for Workflows (Leave/Medical)
    # These are specific people, not just roles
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
        # Indexing employee_id for fast login performance (40k users)
        indexes = [
            models.Index(fields=['employee_id']),
        ]

    def __str__(self):
        return f"{self.employee_id} - {self.get_full_name()}"
    
class NavLink(models.Model):
    title = models.CharField(max_length=100)
    url_name = models.CharField(max_length=100)
    # Update this line specifically:
    icon_image_name = models.CharField(
        max_length=100, 
        null=True,      # Allows the database to store a NULL value
        blank=True      # Allows the Django Admin form to be submitted while empty
    )
    parent = models.ForeignKey(
        'self', 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True, 
        related_name='children'
    )
    # This many-to-many field controls who sees what
    permitted_roles = models.ManyToManyField(Role)

    def __str__(self):
        return self.title