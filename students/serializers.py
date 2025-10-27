# students/serializers.py
from rest_framework import serializers
from .models import Student, Course

#  Serializer for Course CRUD
class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'

# Serializer for Student CRUD (nested to show enrolled courses)
class StudentSerializer(serializers.ModelSerializer):
    enrolled_courses = CourseSerializer(many=True, read_only=True)
    
    class Meta:
        model = Student
        fields = ['id', 'first_name', 'last_name', 'email', 'enrolled_courses']

# Serializer for Enrollment (to handle POST data for linking)
class EnrollmentSerializer(serializers.Serializer):
    course_id = serializers.IntegerField()