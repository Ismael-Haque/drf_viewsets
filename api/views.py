from django.shortcuts import render, get_object_or_404
from rest_framework import viewsets, status
from rest_framework.response import Response
from . import models
from . import serializers


# Create your views here.
class EmployeeViewset(viewsets.ViewSet):
    def list(self, request):
        queryset = models.EmployeeModel.objects.all()
        serializer = serializers.EmployeeSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def create(self, request):
        serializer = serializers.EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def retrieve(self, request, pk=None):
        employee = get_object_or_404(models.EmployeeModel, pk=pk)
        serializer = serializers.EmployeeSerializer(employee)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def update(self, request, pk=None):
        employee = get_object_or_404(models.EmployeeModel, pk=pk)
        serializer = serializers.EmployeeSerializer(employee, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def delete(self, request, pk=None):
        employee = get_object_or_404(models.EmployeeModel, pk=pk)
        employee.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
