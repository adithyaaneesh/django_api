from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializer import StudentSerializer
from .models import Student
# Create your views here.

# list all students
@api_view(['GET'])
def student_list(request):
    student = Student.objects.all()
    serializer = StudentSerializer(student, many=True)
    return Response(serializer.data)

# add new student 
@api_view(['POST'])
def add_student(request):
    is_many = isinstance(request.data, list)
    serializer = StudentSerializer(data =request.data, many = is_many)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)

# update student details
@api_view(['POST'])
def update_student(request, id):
    student = Student.objects.get(id=id)
    serializer = StudentSerializer(instance=student, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)

# delete a student
@api_view(['DELETE'])
def delete_student(request,id):
    student = get_object_or_404(Student,id=id)
    student.delete()
    return Response({"message": "Student deleted successfully"})