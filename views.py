from django.shortcuts import render, redirect
from .models import Student

# Home Page
def home(request):
    return render(request, 'home.html')

# Add Student
def add_student(request):
    if request.method == "POST":
        name = request.POST['name']
        email = request.POST['email']
        age = request.POST['age']

        Student.objects.create(name=name, email=email, age=age)

        return redirect('/view/')

    return render(request, 'add.html')

# View Students
def view_students(request):
    students = Student.objects.all()
    return render(request, 'view.html', {'students': students})

# Edit Student
def edit_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.age = request.POST['age']
        student.save()

        return redirect('/view/')

    return render(request, 'edit.html', {'student': student})

# Delete Student
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('/view/')