from django.contrib.admin.forms import AdminAuthenticationForm
from django.contrib.auth.views import LoginView
from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('register/', views.student_register, name='student_register'),
    path('student/<int:pk>/', views.student_profile, name='student_profile'),
    path('login/', LoginView.as_view(
        template_name='enrollment/login.html',
        authentication_form=AdminAuthenticationForm,
        next_page='student_list'), name='login'),
    path('demo-login/', views.demo_login, name='demo_login'),
    path('register-admin/', views.admin_register, name='admin_register'),
    path('logout/', views.logout_view, name='logout'),
]