from django.shortcuts import render, get_object_or_404
from .models import Student, Teacher

def student_list(request):
    students = Student.objects.all().order_by('name')
    return render(request, 'school/student_list.html', {'students': students})

def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'school/student_detail.html', {'student': student})

def teacher_list(request):
    teachers = Teacher.objects.all().order_by('name')
    return render(request, 'school/teacher_list.html', {'teachers': teachers})
