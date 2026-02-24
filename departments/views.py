from django.views import View
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentModelForm
from django.forms import modelformset_factory

class DepartmentStudentListView(View):

    def get(self, request, dept_name):
        # Fetch students belonging to department
        students = Student.objects.filter(department=dept_name)

        # Send data to template
        context = {
            "department": dept_name,
            "students": students
        }

        return render(
            request,
            "departments/student_list.html",
            context
        )
    


   


def student_create_view(request):
    if request.method == "POST":
        form = StudentModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("student_list")
    else:
        form = StudentModelForm()

    return render(request, "departments/student_form.html", {"form": form})

# READ (LIST ALL)
def student_list_view(request):
    students = Student.objects.all()
    return render(request, "departments/student_list.html", {"students": students})

# UPDATE
def student_update_view(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        form = StudentModelForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect("student_list")
    else:
        form = StudentModelForm(instance=student)

    return render(request, "departments/student_form.html", {"form": form})


# DELETE
def student_delete_view(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    return redirect("student_list")

# BULK ADD VIEW
def student_bulk_add_view(request):

    StudentFormSet = modelformset_factory(
        Student,
        form=StudentModelForm,
        extra=3
    )

    if request.method == "POST":
        formset = StudentFormSet(
            request.POST,
            queryset=Student.objects.none()
        )

        if formset.is_valid():

            for form in formset:
                if form.cleaned_data:   # ⭐ SAVE ONLY FILLED FORMS
                    form.save()

            return redirect("student_list")

    else:
        formset = StudentFormSet(queryset=Student.objects.none())

    return render(
        request,
        "departments/student_bulk_add.html",
        {"formset": formset}
    )