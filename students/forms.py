from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model=Student
        fields=['student_number', 'first_name', 'last_name', 'email', 'field_of_study', 'gpa']
        labels={'student_number': "Student Number",
                'first_name': 'First Name',
                'last_name': 'Last Name',
                'email': 'Email',
                'field_of_study': 'Field of Study',
                'gpa': 'GPA',
                }
        # widgits is django rep of html input element handles rendrring and extraction of data from a get or post dictionary. 
        widgits={
            'student_number': forms.NumberInput(attrs={'class':"form_control"}), 
            'first_name': forms.TextInput(attrs={'class':"form_control"}),
            'last_name': forms.TextInput(attrs={'class':"form_control"}), 
            'email': forms.EmailInput(attrs={'class':"form_control"}), 
            'field_of_study': forms.TextInput(attrs={'class':"form_control"}),
            'gpa': forms.NumberInput(attrs={'class':"form_control"})
        }