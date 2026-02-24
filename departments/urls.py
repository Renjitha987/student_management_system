from django.urls import path
from .views import (
    DepartmentStudentListView,
    student_create_view,
    student_list_view,
    student_update_view,
    student_delete_view,
    student_bulk_add_view,
)

urlpatterns = [

    # show all students
    path("students/", student_list_view, name="student_list"),

    # add student
    path("student/add/", student_create_view, name="student_add"),

    # edit student
    path("student/edit/<int:pk>/", student_update_view, name="student_edit"),

    # delete student
    path("student/delete/<int:pk>/", student_delete_view, name="student_delete"),

    # bulk add
    path("bulk-add/", student_bulk_add_view, name="bulk_add"),

    # ⭐ department filter (ALWAYS LAST)
    path("<str:dept_name>/", DepartmentStudentListView.as_view(), name="department_students"),
]

