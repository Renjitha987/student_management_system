from django.db import models

class Course(models.Model):
    course_name = models.CharField(max_length=100)
    course_code = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return self.course_name





class student(models.Model):
    name = models.CharField(max_length=100)
    register_number = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True)
    year_of_study = models.IntegerField()
    phone_number = models.CharField(
        max_length=15,
        null=True,
        blank=True
    )
    courses = models.ManyToManyField(Course)

    def __str__(self):
        return self.name

# Create your models here.
