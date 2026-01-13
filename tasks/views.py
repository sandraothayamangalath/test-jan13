from django.shortcuts import render
from rest_framework import generics
from .models import Task,employee
from .serializers import TaskSerializer,EmployeeSerializer,EmployeeTaskSerializer

class TaskListCreateView(generics.ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

class TaskRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    lookup_field = 'id'

class EmployeeCreateView(generics.CreateAPIView):
    serializer_class = EmployeeSerializer
    queryset = employee.objects.all()


class EmployeeTaskAssignView(generics.ListAPIView):
    serializer_class = EmployeeTaskSerializer
    queryset = employee.objects.all()

    # def get_queryset(self):
    #     employee_id = self.kwargs['employee_id']
    #     return Task.objects.filter(employees__id=employee_id)