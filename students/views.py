from django.shortcuts import render
from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Student, Course
from .serializers import StudentSerializer, CourseSerializer, EnrollmentSerializer

# --- Student Management (List, Create, Retrieve, Update, Destroy) ---
class StudentListCreateView(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class StudentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

# --- Course Management (List, Create, Retrieve, Update, Destroy) ---
class CourseListCreateView(generics.ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

class CourseDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

# --- Link course to students (Custom APIView) ---
class StudentEnrollmentView(APIView):
    """
    POST: Enroll a student in a course.
    URL: /students/{student_id}/enroll/
    Body: {"course_id": 1}
    """
    def post(self, request, pk):
        try:
            student = Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            return Response({"detail": "Student not found."}, status=status.HTTP_404_NOT_FOUND)

        serializer = EnrollmentSerializer(data=request.data)
        if serializer.is_valid():
            course_id = serializer.validated_data['course_id']
            try:
                course = Course.objects.get(pk=course_id)
                student.enrolled_courses.add(course) # Add the course
                # Use the StudentSerializer to return the updated student data
                return Response(
                    StudentSerializer(student).data, 
                    status=status.HTTP_200_OK
                )
            except Course.DoesNotExist:
                return Response({"detail": "Course not found."}, status=status.HTTP_404_NOT_FOUND)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)