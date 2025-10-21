from django.urls import path
from . import views

urlpatterns = [
      path('contact_form', views.contact_form, name = 'contact_form'),
      path('admin/messages/', views.view_contact_messages, name='view_contact_messages'),
      path('admin/messages/delete/<int:message_id>/', views.delete_message, name='delete_message'),
      path('admin/messages/reply/<int:message_id>/', views.reply_message, name='reply_message'),

]