from django.conf import settings
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.http import Http404
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from .models import Student
from .forms import StudentForm

@staff_member_required(login_url='login')
def student_list(request):
    students = Student.objects.all()
    return render(request, 'enrollment/student_list.html', {'students': students})

@staff_member_required(login_url='login')
def student_profile(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'enrollment/student_profile.html', {'student': student})

@staff_member_required(login_url='login')
def student_register(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        student = form.save()
        return redirect('student_profile', pk=student.pk)
    return render(request, 'enrollment/student_register.html', {'form': form})

@require_POST
def demo_login(request):
    if not settings.DEBUG:   # works only during development
        raise Http404
    user, created = User.objects.get_or_create(
        username='demo_admin', defaults={'is_staff': True})
    login(request, user)
    return redirect('student_list')

def admin_register(request):
    if not settings.DEBUG:
        raise Http404
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        user = form.save(commit=False)
        user.is_staff = True
        user.save()
        login(request, user)
        return redirect('student_list')
    return render(request, 'enrollment/admin_register.html', {'form': form})

@require_POST
def logout_view(request):
    logout(request)
    return redirect('login')