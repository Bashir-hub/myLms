from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect
from .models import LiveSession
from courses.models import Course
from django.contrib import messages

def is_teacher(user):
    return user.is_authenticated and user.role == 'teacher'

@login_required
@user_passes_test(is_teacher)
def create_live_session(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        course_id = request.POST.get('course_id')
        scheduled_at = request.POST.get('scheduled_at')
        meeting_link = request.POST.get('meeting_link')

        course = Course.objects.get(id=course_id)

        LiveSession.objects.create(
            title=title,
            course=course,
            scheduled_at=scheduled_at,
            meeting_link=meeting_link,
            host=request.user,
        )

        messages.success(request, "Live session created successfully.")
        return redirect('teacher_dashboard')

    teacher_courses = Course.objects.filter(teacher=request.user)
    return render(request, 'livesession/create_session.html', {'courses': teacher_courses})

@login_required
def join_live_sessions(request):
    sessions = LiveSession.objects.filter(is_active=True).order_by('scheduled_at')
    return render(request, 'livesession/join_sessions.html', {'sessions': sessions})
