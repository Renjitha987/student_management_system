from django.urls import path 
from . import views #  . stands for  the current directory

urlpatterns = [ 
    path('students-home/', views.home, name='students_home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('students/<str:student_name>/', views.student_info, name='student_info'),
    path('year/<int:year>/', views.check_year, name='check_year'),
    path('marks/<int:m1>/<int:m2>/', views.add_marks, name='add_marks'),
]
