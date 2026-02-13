from django.urls import path

from .views import (
    EmployeeListCreate,
    EmployeeDelete,
    AttendanceListCreate
)
from .views import employee_list, add_employee, delete_employee, attendance_list, mark_attendance, home


urlpatterns = [
    
    path('', home),
    path('employees/', employee_list),
    path('employees/add/', add_employee),
    path('employees/delete/<int:pk>/', delete_employee),

    path('attendance/', attendance_list),
    path('attendance/add/', mark_attendance), # type: ignore
   
    path('employees/', EmployeeListCreate.as_view()),
    path('employee/<int:pk>/', EmployeeDelete.as_view()),
    path('attendance/', AttendanceListCreate.as_view()),




]