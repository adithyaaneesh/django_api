from django.urls import path
from . import views

urlpatterns = [
    path('api/all_students', views.student_list,name='all_students'),
    path('api/add_student', views.add_student,name='add_student'),    
    path('api/update_student/<int:id>/', views.update_student,name='update_student'),
    path('api/delete_student/<int:id>/', views.delete_student,name='delete_student'),
]