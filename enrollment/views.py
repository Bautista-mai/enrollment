from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render, get_object_or_404, redirect
from .models import Student
from .forms import StudentForm

@staff_member_required
def student_list(request):
    students = Student.objects.all()
    return render(request, 'enrollment/student_list.html', {'students': students})

@staff_member_required
def student_profile(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'enrollment/student_profile.html', {'student': student})

@staff_member_required
def student_register(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        student = form.save()
        return redirect('student_profile', pk=student.pk)
    return render(request, 'enrollment/student_register.html', {'form': form})