from rest_framework import status
from rest_framework.decorators import api_view
from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from django.db.models import Q

from studentapp.models import Student, Course
from studentapp.serializers import StudentSerializer, CourseSerializer

@api_view(['GET', 'POST'])
def student_list_create(request):
    if request.method == 'GET':
        qs = Student.objects.all()
        serializer = StudentSerializer(qs, many=True)
        return Response(serializer.data)

    # POST
    serializer = StudentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def student_detail_update_delete(request, pk: int):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'GET':
        serializer = StudentSerializer(student)
        return Response(serializer.data)

    if request.method in ('PUT', 'PATCH'):
        partial = (request.method == 'PATCH')
        serializer = StudentSerializer(student, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)  # 200
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    student.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(['GET', 'POST'])
def course_list_create(request):
    """
    GET  /api/course?q=programming  -> siyahı + axtarış (name/content)
    POST /api/course                -> create
    """
    if request.method == 'GET':
        q = request.GET.get('q')
        qs = Course.objects.all().order_by('id')
        if q:
            qs = qs.filter(Q(name__icontains=q) | Q(content__icontains=q))
        ser = CourseSerializer(qs, many=True)
        return Response(ser.data, status=status.HTTP_200_OK)

    ser = CourseSerializer(data=request.data)
    if ser.is_valid():
        ser.save()
        return Response(ser.data, status=status.HTTP_201_CREATED)
    return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def course_detail_update_delete(request, pk: int):
    """
    GET    /api/course/<pk>
    PUT    /api/course/<pk>
    PATCH  /api/course/<pk>
    DELETE /api/course/<pk>
    """
    course = get_object_or_404(Course, pk=pk)

    if request.method == 'GET':
        return Response(CourseSerializer(course).data)

    if request.method in ('PUT', 'PATCH'):
        partial = (request.method == 'PATCH')
        ser = CourseSerializer(course, data=request.data, partial=partial)
        if ser.is_valid():
            ser.save()
            return Response(ser.data)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

    course.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)