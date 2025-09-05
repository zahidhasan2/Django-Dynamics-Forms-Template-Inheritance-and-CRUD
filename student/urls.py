

from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    # path('home/', views.home,name='home'), #funtion based
    path('home/', views.StudentList.as_view(),name='home'),# class based
    # path('create/', views.create_student,name='create_student'),# function based
    path('create/', views.CreateStudent.as_view(),name='create_student'),# class based
    # path('edit/<int:id>/',views.update_student,name='update_student'),# function
    path('edit/<int:id>/',views.updateStudentData.as_view(),name='update_student'),# class based
    # path('delete/<int:id>/',views.delete_student,name='delete_student'),# function
    path('delete/<int:id>/',views.DeleteStudent.as_view(),name='delete_student'),# class
]