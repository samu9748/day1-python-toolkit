from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    phone = forms.CharField(
        max_length=10,
        min_length=10,
        widget=forms.TextInput(attrs={
            'type': 'tel',
            'maxlength': '10',
            'pattern': '[0-9]{10}',
            'placeholder': 'Enter 10 digit phone number'
        })
    )

    class Meta:
        model = Student
        fields = ['name', 'age', 'email', 'phone', 'course']