from django.urls import path
from . import views

urlpatterns = [
    path('Materials', views.material, name = 'material'),
    path('Admin/course_list/', views.course_list, name = 'course_list'),
    path('Admin/course_add/', views.course_add, name = 'course_add'),
    path('Admin/course_edit/', views.course_edit, name = 'course_edit'),
    path('admin/courses/approve/<int:course_id>/', views.course_approve, name='course_approve'),
    path('Admin/course_edit/<int:course_id>/', views.course_edit, name='course_edit'),
    path('teacher/courses/', views.teacher_courses, name='teacher_courses'),
    path('upload_material/', views.upload_material, name='upload_material'),
    path('available_courses/', views.available_courses, name='available_courses'),
    path('enroll/<int:course_id>/', views.enroll_course, name='enroll_course'),
    path('my_courses/', views.my_enrolled_courses, name='my_courses'),
    path('materials/', views.view_materials, name='material'),
    path('teacher/enrollments/', views.view_teacher_enrollments, name='teacher_enrollments'),
    path('admin/enrollments/', views.view_all_enrollments, name='admin_enrollments'),
    path('teacher/send_announcement/', views.send_announcement, name='send_announcement'),
    path('student/announcements/', views.student_announcements, name='student_announcements'),
    path('admin/view_enrollments/', views.view_all_enrollments, name='view_all_enrollments'),
    path('admin/courses/approve/', views.approve_courses_list, name='approve_courses_list'),
    

   ]