from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name = 'firstapp_home'),
    path('contact', views.contact, name = 'contact'),
    path('about', views.about, name = 'about'),
    path('login_view', views.login_view, name = 'login_view'),
    path('register', views.register, name = 'register'),
    path('student_dashboard', views.student_dashboard, name = 'student_dashboard'),
    path('teacher_dashboard', views.teacher_dashboard, name = 'teacher_dashboard'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/site_analysis/', views.site_analysis, name='site_analysis'),
    path('logout/', views.user_logout, name='logout'),
    path('admin/users/', views.user_list, name='user_list'),
    path('admin/users/<int:user_id>/edit/', views.edit_user, name='edit_user'),
    path('admin/users/<int:user_id>/deactivate/', views.deactivate_user, name='deactivate_user'),
    path('admin/users/<int:user_id>/promote/', views.promote_user_to_admin, name='promote_user'),
    path('admin/users/<int:user_id>/toggle_active/', views.toggle_user_active, name='toggle_user_active'),
    path('admin/users/<int:user_id>/toggle_admin/', views.toggle_user_admin, name='toggle_user_admin'),
    path('admin/users/<int:user_id>/toggle_role/', views.toggle_user_role, name='toggle_user_role'),
    path('admin/users/', views.admin_user_list, name='admin_user_list'),
    path('profile/update/', views.update_profile, name='update_profile'),
    

]

