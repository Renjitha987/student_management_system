#from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to the Home Page")

def about(request):
    return HttpResponse("This is the About Page")

def contact(request):
    return HttpResponse("This is the Contact Page")


def student_info(request, student_name):
    return HttpResponse(f"Welcome, {student_name}")

def check_year(request, year):
    if year == 1:
        return HttpResponse("Junior Student")
    elif year == 2:
        return HttpResponse("Senior Student")
    elif year == 3:
        return HttpResponse("Final Year Student")
    else:
        return HttpResponse("Invalid Year")
    
def add_marks(request, m1, m2):
    total = m1 + m2
    average = total / 2
    return HttpResponse(f"Total: {total}<br>Average: {average}")