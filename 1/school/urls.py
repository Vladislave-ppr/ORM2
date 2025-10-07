from django.urls import path
from . import views

app_name = 'school'

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('students/<int:pk>/', views.student_detail, name='student_detail'),
    path('teachers/', views.teacher_list, name='teacher_list'),
]
