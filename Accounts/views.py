from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required, user_passes_test
from Accounts.models import CustomUser, Profile
from courses.models import Course, Enrollment, Announcement
from assignments.models import Assignment, AssignmentSubmission
from courses.models import Material
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth import logout
 

# Create your views here.
def home(request):
    total_students = CustomUser.objects.filter(role='student').count()
    total_teachers = CustomUser.objects.filter(role='teacher').count()
    total_courses = Course.objects.all().count()
    
    return render(request, 'Accounts/index.html', {'total_students': total_students, 'total_teachers': total_teachers, 'total_courses': total_courses,})
     
               
def contact(request):
    
    return render(request, 'Accounts/contact.html')

def about(request):
    return render(request, 'Accounts/about.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            if user.is_active:
                login(request, user)

            # Redirect based on role
            if user.role == 'student':
                return redirect('student_dashboard')
            elif user.role == 'teacher':
                return redirect('teacher_dashboard')
            elif user.role == 'admin':
                return redirect('admin_dashboard')
            else:
              messages.error(request, "Unknown role.")
        else:
            messages.error(request, "Account is inactive.")
    else:
        messages.error(request, "Invalid username or password.")

    return render(request, "Accounts/login.html")

User = get_user_model()

def register(request):

    if request.method == 'POST':
        
        full_name = request.POST.get('full_name', '').strip()
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        role = request.POST.get('role')

        if ' ' in full_name:
            first_name, last_name = full_name.split(' ', 1)
        else:
             first_name = full_name
             last_name = ''

        # Check if username already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken')
            return redirect('register')

        # Create the user manually
        user = User(
            first_name=first_name,
            last_name=last_name,
            username=username,
            email=email,
            role=role,
            password=make_password(password)  # important: hash the password
        )
        user.save()
        messages.success(request, 'Account created! You can now log in.')
        return redirect('login_view')
    return render(request, 'Accounts/register.html')

def is_student(user):
    return user.role == 'student'

@login_required
@user_passes_test(is_student)
def student_dashboard(request):
    return render(request, 'Accounts/student_dashboard.html')


def is_teacher(user):
    return user.role == 'teacher'

@login_required
@user_passes_test(is_teacher)
def teacher_dashboard(request):
    return render(request, 'Accounts/teacher_dashboard.html')

def is_admin(user):
    return user.role == 'admin'
@login_required
@user_passes_test(lambda u: u.role == 'admin')
def admin_dashboard(request):
    from courses.models import Course, Enrollment
    from Accounts.models import CustomUser

    total_students = CustomUser.objects.filter(role='student').count()
    total_teachers = CustomUser.objects.filter(role='teacher').count()
    total_admins = CustomUser.objects.filter(role='admin').count()
    total_courses = Course.objects.count()
    total_enrollments = Enrollment.objects.count()

    context = {
        'total_students': total_students,
        'total_teachers': total_teachers,
        'total_admins': total_admins,
        'total_courses': total_courses,
        'total_enrollments': total_enrollments,
    }
    return render(request, 'Accounts/admin_dashboard.html', context)



def site_analysis(request):
    return render(request, 'Accounts/site_analysis.html')

def user_logout(request):
    logout(request)
    return redirect('login_view')  # Or redirect to your general login page or homepage


# View all users
def user_list(request):
    users = CustomUser.objects.all()
    return render(request, 'accounts/user_list.html', {'users': users})

# Edit user (you can expand this later with a form)
def edit_user(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)
    if request.method == 'POST':
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.email = request.POST.get('email')
        user.save()
        messages.success(request, 'User updated successfully.')
        return redirect('user_list')
    return render(request, 'accounts/edit_user.html', {'user': user})

# Deactivate user
def deactivate_user(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)
    user.is_active = False
    user.save()
    messages.warning(request, 'User has been deactivated.')
    return redirect('user_list')

# Promote to admin

@user_passes_test(lambda u: u.is_staff)
def promote_user_to_admin(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)

    if user.role == 'teacher':
            # Promote to admin
            user.role = 'admin'
            user.is_staff = True
            messages.success(request, f"{user.username} has been promoted to Admin.")
    elif user.role == 'admin':
            # Revoke admin, return to teacher
            user.role = 'teacher'
            user.is_staff = False
            messages.success(request, f"{user.username} has been revoked from Admin and returned to Teacher.")

    user.save(update_fields=['role', 'is_staff'])
    return redirect('user_list')

@user_passes_test(lambda u: u.is_staff)
def toggle_user_active(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)
    user.is_active = not user.is_active
    user.save()
    return redirect('user_list')  # or your actual route

# This only toggles is_staff but not role
@user_passes_test(lambda u: u.is_staff)
def toggle_user_admin(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)
    user.is_staff = not user.is_staff
    user.save()
    return redirect('user_list')

@user_passes_test(lambda u: u.is_staff)
def toggle_user_role(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)

    if user.role == 'teacher':
        user.role = 'admin'
        messages.success(request, f'{user.username} role changed to Admin.')
    elif user.role == 'admin':
        user.role = 'teacher'
        messages.success(request, f'{user.username} role reverted to Teacher.')

    user.save(update_fields=['role'])
    return redirect('user_list')

def is_admin(user):
    return user.role == 'admin'

@login_required
@user_passes_test(is_admin)
def site_analysis(request):
    student_count = CustomUser.objects.filter(role='student').count()
    teacher_count = CustomUser.objects.filter(role='teacher').count()
    course_count = Course.objects.count()
    enrollment_count = Enrollment.objects.count()
    assignment_count = Assignment.objects.count()
    submission_count = AssignmentSubmission.objects.count()
    announcement_count = Announcement.objects.count()

    context = {
        'student_count': student_count,
        'teacher_count': teacher_count,
        'course_count': course_count,
        'enrollment_count': enrollment_count,
        'assignment_count': assignment_count,
        'submission_count': submission_count,
        'announcement_count': announcement_count,
    }
    return render(request, 'Accounts/site_analysis.html', context)

@user_passes_test(lambda u: u.role == 'admin')
def admin_user_list(request):
    teachers = CustomUser.objects.filter(role='teacher')
    return render(request, 'Accounts/admin_user_list.html', {'teachers': teachers})

@login_required
def update_profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        bio = request.POST.get('bio')
        photo = request.FILES.get('photo')

        if bio:
            profile.bio = bio
        if photo:
            profile.photo = photo

        profile.save()
        messages.success(request, "Profile updated successfully.")
        # ✅ Redirect to respective dashboard
        if request.user.role == 'student':
            return redirect('student_dashboard')
        elif request.user.role == 'teacher':
            return redirect('teacher_dashboard')
        else:
            return redirect('home')  # Fallback if role is not recognized

    return render(request, 'Accounts/update_profile.html', {'profile': profile})














