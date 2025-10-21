from django.shortcuts import get_object_or_404
from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required, user_passes_test
from Accounts.models import CustomUser
from courses.models import Course
from .models import Assignment, AssignmentSubmission
from courses.models import Enrollment


# Create your views here.
def assignment(request):
    return render(request, 'assignments/assignment.html')

def grade(request):
    return render(request, 'assignments/grade.html')

@login_required
def create_assignment(request):
    teacher_courses = Course.objects.filter(teacher=request.user)

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        course_id = request.POST.get('course')
        due_date = request.POST.get('due_date')

        if not (title and description and course_id and due_date):
            messages.error(request, "All fields are required.")
            return redirect('create_assignment')

        try:
            course = get_object_or_404(Course, id=course_id)
            Assignment.objects.create(
                course=course,
                title=title,
                description=description,
                due_date=due_date,
                assigned_by=request.user
            )
            messages.success(request, "Assignment created successfully.")
            return redirect('create_assignment')
        except Exception as e:
            messages.error(request, f"Error: {str(e)}")

    return render(request, 'assignments/create_assignment.html', {'courses': teacher_courses})

@login_required
def assignment_list(request):
    enrolled_courses = Enrollment.objects.filter(student=request.user).values_list('course', flat=True)
    assignments = Assignment.objects.filter(course__in=enrolled_courses)
    return render(request, 'assignments/student_assignments.html', {'assignments': assignments})


@login_required
def submit_assignment(request, assignment_id):
    assignment = get_object_or_404(Assignment, id=assignment_id)
    if request.method == 'POST':
        uploaded_file = request.FILES.get('file')
        if uploaded_file:
            AssignmentSubmission.objects.create(
                assignment=assignment,
                student=request.user,
                file=uploaded_file
            )
            messages.success(request, "Assignment submitted successfully.")
            return redirect('assignment')
        else:
            messages.error(request, "Please upload a file.")
    return render(request, 'assignments/submit_assignment.html', {'assignment': assignment})


@login_required
def view_grades(request):
    submissions = AssignmentSubmission.objects.filter(student=request.user, graded=True)
    return render(request, 'assignments/view_grades.html', {'submissions': submissions})


def is_teacher(user):
    return user.role == 'TEACHER'

@login_required
def submitted_assignments(request):
    submissions = AssignmentSubmission.objects.filter(assignment__assigned_by=request.user)
    return render(request, 'assignments/submitted_assignments.html', {'submissions': submissions})

@login_required
def grade_submission(request, submission_id):
    submission = get_object_or_404(AssignmentSubmission, id=submission_id)

    if request.method == 'POST':
        grade = request.POST.get('grade')
        submission.grade = grade
        submission.graded = True
        submission.save()
        messages.success(request, 'Assignment graded successfully!')
        return redirect('submitted_assignments')

    return render(request, 'assignments/grade_submission.html', {'submission': submission})
