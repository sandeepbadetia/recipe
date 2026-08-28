from django.contrib import admin
from .models import Department,Student

# Register your models here.
from .models import *
admin.site.register(Recipe)
admin.site.register(Department)
admin.site.register(Student)
admin.site.register(StudentID)