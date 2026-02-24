from django.db import models

class StudentProfile(models.Model):
    student_name = models.CharField(max_length=100)
    register_number = models.CharField(max_length=20, unique=True)
    year_of_study = models.PositiveSmallIntegerField()
    department = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.student_name} ({self.register_number})"
