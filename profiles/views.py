from django.views import View
from django.shortcuts import render, get_object_or_404
from .models import StudentProfile
from .forms import StudentForm


class StudentProfileView(View):
    def get(self, request, reg_no):
        student = get_object_or_404(StudentProfile, register_number=reg_no)
        return render(request, 'profiles/Student_profile.html', {
            'student': student
        })
def student_form_view(request):

    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            data = form.cleaned_data
            return render(request, "profiles/success.html", {"data": data})

    else:
        form = StudentForm()

    return render(request, "profiles/student_form.html", {"form": form})