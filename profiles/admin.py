from django.contrib import admin
from .models import StudentProfile
# password admin123
# admin.site.register(StudentProfile)
@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('student_name', 'register_number', 'year_of_study', 'department')
    search_fields = ('student_name', 'register_number')
    list_filter = ('year_of_study', 'department')