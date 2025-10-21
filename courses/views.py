from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required, user_passes_test
from Accounts.models import CustomUser
from .models import Course, Enrollment, Announcement
from .models import Material 
from django.shortcuts import get_object_or_404


# Create your views here.

def material(request):

    return render(request, 'courses/material.html')

def teacher_courses(request):
    return user.is_authenticated and user.role == 'teacher'


def is_teacher(user):
    return user.is_authenticated and user.role == 'teacher'

@login_required
@user_passes_test(is_teacher)
def teacher_courses(request):
    courses = Course.objects.filter(teacher=request.user)
    return render(request, 'courses/teacher_courses.html', {'courses': courses})

login_required
def upload_material(request):
    if request.method == 'POST':
        course_id = request.POST.get('course')
        title = request.POST.get('title')
        uploaded_file = request.FILES.get('file')

        if not course_id or not title or not uploaded_file:
            messages.error(request, "All fields are required.")
            return redirect('upload_material')

        try:
            course = Course.objects.get(id=course_id, teacher=request.user)
        except Course.DoesNotExist:
            messages.error(request, "Invalid course selection.")
            return redirect('upload_material')

        material = Material.objects.create(
            course=course,
            title=title,
            file=uploaded_file,
            uploaded_by=request.user
        )
        messages.success(request, "Material uploaded successfully.")
        return redirect('upload_material')

    teacher_courses = Course.objects.filter(teacher=request.user)
    return render(request, 'courses/upload_material.html', {'courses': teacher_courses})

@login_required
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses/course_list.html', {'courses': courses})

@login_required
def course_add(request):
    teachers = CustomUser.objects.filter(role='teacher')
    if request.method == 'POST':
        title = request.POST['title']
        description = request.POST['description']
        teacher = CustomUser.objects.get(id=request.POST['teacher'])
        Course.objects.create(title=title, description=description, teacher=teacher)
        messages.success(request, "Course created successfully.")
        return redirect('course_list')
    return render(request, 'courses/course_add.html', {'teachers': teachers})

@login_required
def course_edit(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    teachers = CustomUser.objects.filter(role='teacher')
    if request.method == 'POST':
        course.title = request.POST['title']
        course.description = request.POST['description']
        course.teacher = CustomUser.objects.get(id=request.POST['teacher'])
        course.save()
        messages.success(request, "Course updated successfully.")
        return redirect('course_list')
    return render(request, 'courses/course_edit.html', {'course': course, 'teachers': teachers})

@login_required
def course_approve(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    course.is_approved = not course.is_approved
    course.save()
    messages.success(request, f"Course {'approved' if course.is_approved else 'unapproved'}.")
    return redirect('course_list')

# Show all approved courses to student
def available_courses(request):
    courses = Course.objects.filter(is_approved=True)
    return render(request, 'courses/available_courses.html', {'courses': courses})

# Enroll in course
def enroll_course(request, course_id):
    course = get_object_or_404(Course, id=course_id, is_approved=True)
    student = request.user

    # Prevent duplicate enrollment
    if Enrollment.objects.filter(student=student, course=course).exists():
        messages.warning(request, "You are already enrolled in this course.")
    else:
        Enrollment.objects.create(student=student, course=course)
        messages.success(request, f"You've successfully enrolled in {course.title}")

    return redirect('available_courses')

# Show student's enrolled courses
def my_enrolled_courses(request):
    enrollments = Enrollment.objects.filter(student=request.user)
    return render(request, 'courses/my_courses.html', {'enrollments': enrollments})

@login_required
def view_materials(request):
    materials = Material.objects.all().order_by('-uploaded_at')  # or filter by enrolled courses
    return render(request, 'courses/view_materials.html', {'materials': materials})

def is_teacher(user):
    return user.is_authenticated and user.role == 'teacher'

@login_required
def view_teacher_enrollments(request):
    teacher_courses = Course.objects.filter(teacher=request.user)
    enrollments = Enrollment.objects.filter(course__in=teacher_courses).select_related('student', 'course')

    context = {
        'enrollments': enrollments
    }
    return render(request, 'courses/teacher_enrollments.html', context)

def is_admin(user):
    return user.is_authenticated and user.role == 'admin'

@login_required
@user_passes_test(is_admin)
def view_all_enrollments(request):
    enrollments = Enrollment.objects.select_related('student', 'course', 'course__teacher')
    
    context = {
        'enrollments': enrollments
    }
    return render(request, 'courses/admin_enrollments.html', context)

def is_teacher(user):
    return user.is_authenticated and user.role == 'teacher'

@login_required
@user_passes_test(is_teacher)
def send_announcement(request):
    teacher_courses = Course.objects.filter(teacher=request.user)

    if request.method == 'POST':
        course_id = request.POST.get('course')
        title = request.POST.get('title')
        message = request.POST.get('message')

        if course_id and title and message:
            course = Course.objects.get(id=course_id)
            Announcement.objects.create(
                course=course,
                title=title,
                message=message,
                created_by=request.user
            )
            messages.success(request, 'Announcement sent successfully!')
            return redirect('send_announcement')

    return render(request, 'courses/send_announcement.html', {'courses': teacher_courses})

@login_required
def student_announcements(request):
    # Get courses the student is enrolled in
    enrolled_courses = Enrollment.objects.filter(student=request.user).values_list('course', flat=True)
    
    # Fetch announcements related to those courses
    announcements = Announcement.objects.filter(course__in=enrolled_courses).order_by('-created_at')
    
    return render(request, 'courses/student_announcements.html', {'announcements': announcements})

@login_required
@user_passes_test(lambda u: u.role == 'admin')
def approve_courses_list(request):
    courses = Course.objects.filter(is_approved=False)
    return render(request, 'courses/approve_courses_list.html', {'courses': courses})
