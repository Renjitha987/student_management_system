from django import forms
from .models import Student
from django.core.exceptions import ValidationError


class StudentModelForm(forms.ModelForm):

     # department dropdown choices
    DEPARTMENT_CHOICES = [
        ("MCA", "MCA"),
        ("MBA", "MBA"),
        ("BCA", "BCA"),
        ("BBA", "BBA"),
    ]
    department = forms.ChoiceField(choices=DEPARTMENT_CHOICES)


    class Meta:
        model = Student
        fields = '__all__'


        # ✅ 4️⃣ CUSTOM LABELS
        labels = {
            'register_number': 'Register No',
            'year': 'Year of Study',
        }

        # ✅ 5️⃣ HELP TEXT
        help_texts = {
            'name': 'Enter full name of the student',
            'register_number': 'Must be unique',
        }

        # ✅ 6️⃣ CUSTOM WIDGETS
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Enter student name',
                'class': 'form-control'
            }),
            'register_number': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'year': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
        }

    # (keep your validation methods below if already present)

        error_messages = {
            'register_number': {
                'unique': 'This register number already exists.',
                'required': 'Register number is required.'
            },
            'name': {
                'required': 'Student name is required.'
            },
            'department': {
                'required': 'Department is required.'
            },
            'year': {
                'required': 'Year is required.'
            }
        }

    # 1️⃣ Custom Field Validation
    def clean_year(self):
        year = self.cleaned_data.get('year')

        if year < 1 or year > 4:
            raise ValidationError("Year must be between 1 and 4.")

        return year

    # 2️⃣ Form Level Validation
    def clean(self):
        cleaned_data = super().clean()

        department = cleaned_data.get('department')
        year = cleaned_data.get('year')

        if department and department.lower() == "mca" and year and year > 2:
            raise forms.ValidationError(
                "MCA students cannot be above year 2."
        )

        return cleaned_data
    