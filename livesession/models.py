from django.db import models
from django.conf import settings
from courses.models import Course

# Create your models here.

class LiveSession(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    host = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    title = models.CharField(max_length=255)
    scheduled_at = models.DateTimeField()
    meeting_link = models.URLField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)


    def __str__(self):
        return self.title
