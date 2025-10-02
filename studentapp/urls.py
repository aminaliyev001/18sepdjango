from django.urls import path
from studentapp import api_fbv
from studentapp.generic_api import StudentListCreate, StudentRetrieveUpdateDestroy

urlpatterns = [
    path('fbv/students', api_fbv.student_list_create, name='fbv_student_list_create'),
    path('fbv/students/<int:pk>', api_fbv.student_detail_update_delete, name='fbv_student_detail'),

    path('generic/students/', StudentListCreate.as_view(), name='generic_list_create'),
    path('generic/students/<int:pk>', StudentRetrieveUpdateDestroy.as_view(), name='generic_retrieve'),

    path('course', api_fbv.course_list_create, name='course_list_create'),
    path('course/<int:pk>', api_fbv.course_detail_update_delete, name='course_detail'),
]