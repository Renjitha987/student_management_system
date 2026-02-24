from django.urls import path
from . import views
from .views import StudentProfileView
from .views import student_form_view

urlpatterns = [
    path('students/<str:reg_no>/', StudentProfileView.as_view(), name='student_profile'),
    path('form/', student_form_view, name='student_form'),
    
]
