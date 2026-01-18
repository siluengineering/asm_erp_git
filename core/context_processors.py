

from .models import NavLink

def menu_links(request):
    """
    ASM ERP Context Processor
    Filters navigation links based on both Role and Department assignments.
    """
    if request.user.is_authenticated:
        # 1. Superusers (Admins) bypass all filters and see everything
        if request.user.is_superuser:
            return {'links': NavLink.objects.all().distinct()}
        
        # 2. Get the user's assigned role and department
        user_role = getattr(request.user, 'role', None)
        user_dept = getattr(request.user, 'department', None)

        if user_role and user_dept:
            # 3. Filter links that match the user's Role AND their Department.
            # We use .distinct() to prevent duplicate entries if a link matches multiple criteria.
            links = NavLink.objects.filter(
                permitted_roles=user_role,
                permitted_departments=user_dept
            ).distinct()
            return {'links': links}
            
        # 4. If a user is logged in but lacks a role or department, show nothing (Safety check)
        return {'links': []}
            
    # 5. Not logged in
    return {'links': []}

def menu_links0000(request):
    if request.user.is_authenticated:
        # 1. If the user is a Superuser (Admin), show everything
        if request.user.is_superuser:
            return {'links': NavLink.objects.all().distinct()}
        
        # 2. For everyone else (PREETY/SM, MD, etc.), show ONLY their permitted roles
        user_role = getattr(request.user, 'role', None)
        if user_role:
            links = NavLink.objects.filter(permitted_roles=user_role).distinct()
            return {'links': links}
            
    # 3. If not logged in or no role assigned, show nothing
    return {'links': []}

def menu_linksLASTWORKING(request):
    if request.user.is_authenticated:
        # 1. Get the logged-in user's role
        user_role = request.user.role 
        
        # 2. If user is a superuser, they see everything
        if request.user.is_superuser:
            links = NavLink.objects.all().distinct()
        else:
            # 3. For PREETY (SM), only show links where her role is in permitted_roles
            links = NavLink.objects.filter(permitted_roles=user_role).distinct()
        
        return {'links': links}
    return {'links': []}

def menu_links2222222(request):
    if request.user.is_authenticated:
        # This removes the role filter just to see if the icons show up
        links = NavLink.objects.all() 
        return {'links': links}
    return {'links': []}

def menu_links11111(request):
    if request.user.is_authenticated:
        # Fetch top-level modules where the user's role is permitted
        user_role = request.user.role
        modules = NavLink.objects.filter(
            parent__isnull=True, 
            permitted_roles=user_role
        ).prefetch_related('children')
        
        return {'sidebar_modules': modules}
    return {}