from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Role, Employee, NavLink, Department

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')

@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ('name', 'rank', 'parent_role')

# We use UserAdmin as the base to handle password encryption correctly
@admin.register(Employee)
class EmployeeAdmin(UserAdmin):
    # list_display: what you see in the main table
    list_display = ('employee_id', 'username', 'department', 'role', 'is_staff')
    search_fields = ('employee_id', 'username')
    list_filter = ('department', 'role', 'is_staff') # Adds a filter sidebar

    # fieldsets: what you see when EDITING an employee
    fieldsets = UserAdmin.fieldsets + (
        ('ASM ERP Profile Assignment', {
            'fields': ('employee_id', 'department', 'role', 'recommender', 'approver'),
        }),
    )

    # add_fieldsets: what you see when CREATING a new employee
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('ASM ERP Profile Assignment', {
            'fields': ('employee_id', 'department', 'role'),
        }),
    )

@admin.register(NavLink)
class NavLinkAdmin(admin.ModelAdmin):
    list_display = ('title', 'url_name', 'parent')
    # Allows you to pick multiple roles and departments for each link
    filter_horizontal = ('permitted_roles', 'permitted_departments')