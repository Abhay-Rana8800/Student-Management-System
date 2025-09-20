from django.shortcuts import render
from .models import Student
from django.http import HttpResponseRedirect
from django.urls import reverse
from .forms import StudentForm
# Create your views here.
def index(request):
    return render(request,'students/index.html',{
        'students':Student.objects.all()
    })

def view_student(request, id):
    # pk is primary key 
    student=Student.objects.get(pk=id)
    # reverse function allow us to avoid hard codding a url
    return HttpResponseRedirect(reverse('index'))

def add(request):
    if request.method== 'POST':
        form=StudentForm(request.POST)
        # to check if the data is valid or not 
        if form.is_valid():
            new_student_number=form.cleaned_data['student_number']
            new_first_name=form.cleaned_data['first_name']
            new_last_name=form.cleaned_data['last_name']
            new_email=form.cleaned_data['email']
            new_field_of_study=form.cleaned_data['field_of_study']
            new_gpa=form.cleaned_data['gpa']

            new_student=Student(
                student_number=new_student_number,
                first_name=new_first_name,
                last_name=new_last_name,
                email=new_email,
                field_of_study= new_field_of_study,
                gpa=new_gpa,
            )
            new_student.save()
            return render(request,'students/add.html',{
                'form':StudentForm(),
                # succes is added because if everything goes fine it will show post that iit is valid and student is added to database
                'success': True
            })
    else:
        form=StudentForm()
    return render(request,'students/add.html',{
        'form':StudentForm()
    })

def edit(request,id):
    if request.method=='POST':
        student=Student.objects.get(pk=id)
        form=StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return render(request, 'students/edit.html',{
                'form': form,
                'success': True
            })
    else:
        student=Student.objects.get(pk=id)
        form=StudentForm(instance=student)
    return render(request, 'students/edit.html',{
        'form':form
    })

def delete(request, id):
    if request.method=='POST':
        student=Student.objects.get(pk=id)
        student.delete()
        # reverse function allow us to remove hard coding a url in our view
    return HttpResponseRedirect(reverse('index'))