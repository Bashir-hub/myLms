from django.urls import path
from . import views

urlpatterns = [
    path('Assignment', views.assignment, name = 'assignment'),
    path('Grades', views.grade, name = 'grade'),
    path('create/', views.create_assignment, name='create_assignment'),
    path('assignments/', views.assignment_list, name='assignment'),
    path('assignments/submit/<int:assignment_id>/', views.submit_assignment, name='submit_assignment'),
    path('assignments/grades/', views.view_grades, name='grade'),
    path('submitted/', views.submitted_assignments, name='submitted_assignments'),
    path('grade/<int:submission_id>/', views.grade_submission, name='grade_submission'),
]