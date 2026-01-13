from django.urls import path
from .views import TaskListCreateView,TaskRetrieveUpdateDestroyView,EmployeeCreateView,EmployeeTaskAssignView

urlpatterns = [
    path('tasks/', TaskListCreateView.as_view(), name='task-list-create'),
    path('tasks/<int:id>/', TaskRetrieveUpdateDestroyView.as_view(), name='task-detail-update-destroy'),
    path('employees/', EmployeeCreateView.as_view(), name='employee-create'),
    path('employees/tasks/', EmployeeTaskAssignView.as_view(), name='employee-tasks'),
]
