# Register your models here.
from django.contrib import admin
from .models import Assignment, AssignmentSubmission

admin.site.register(Assignment)
admin.site.register(AssignmentSubmission)
