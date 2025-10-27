"""
URL configuration for edutracker_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# students/urls.py
from django.urls import path
from .views import (
    StudentListCreateView, StudentDetailView, StudentEnrollmentView,
    CourseListCreateView, CourseDetailView
)

urlpatterns = [
    # Student Endpoints (CRUD)
    path('students/', StudentListCreateView.as_view(), name='student-list-create'),
    path('students/<int:pk>/', StudentDetailView.as_view(), name='student-detail'),
    
    # Enrollment Endpoint (Link course to students)
    path('students/<int:pk>/enroll/', StudentEnrollmentView.as_view(), name='student-enroll'),
    
    # Course Endpoints (CRUD)
    path('courses/', CourseListCreateView.as_view(), name='course-list-create'),
    path('courses/<int:pk>/', CourseDetailView.as_view(), name='course-detail'),
]