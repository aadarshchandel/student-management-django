from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('roll_number', 'first_name', 'last_name', 'course', 'email')
    search_fields = ('first_name', 'last_name', 'roll_number', 'email')
    list_filter = ('course',)