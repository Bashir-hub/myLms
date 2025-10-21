# Register your models here.

from django.contrib import admin
from .models import ForumPost, Comment

admin.site.register(ForumPost)
admin.site.register(Comment)

