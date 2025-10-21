


from django.contrib import admin
from .models import Course, Material, Enrollment

# Register your models here.
# in courses/admin.py


admin.site.register(Course)
admin.site.register(Material)
admin.site.register(Enrollment)

