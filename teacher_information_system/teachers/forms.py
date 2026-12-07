from django import forms

from .models import Teacher, next_teacher_id


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = [
            "first_name",
            "last_name",
            "email",
            "department",
            "contact_number",
        ]
        widgets = {
            "first_name": forms.TextInput(attrs={"class": "form-control"}),
            "last_name": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "department": forms.TextInput(attrs={"class": "form-control"}),
            "contact_number": forms.TextInput(attrs={"class": "form-control"}),
        }

    def save(self, commit=True):
        teacher = super().save(commit=False)
        if not teacher.teacher_id:
            teacher.teacher_id = next_teacher_id()
        if commit:
            teacher.save()
            self.save_m2m()
        return teacher
