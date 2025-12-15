# 1. Create a vertual env:
`python -m venv name_of_venv`
# 2. Create *requirements.txt* and add the following packages:
```
Django
djangorestframework
```
# 3. Activate the environment & Install these packages:
`pip install -r requirements.txt`
# 4. Start project named **drf_viewsets** 
`django-admin startproject drf_viewsets .`
# 5. Create an app named **api**
`python manage.py startapp api`
# 6. Now that **api** app has been created we have open *settings.py* file of the main project folder and traverse untill we find variable named as **INSTALLED_APPS**. Then we append the installed app name and **rest_framework** to it.
```python
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework", # for rest framework (newly added)
    "api", # for api app (newly added)
]

```
# 7. Go to **models.py** file inside **api** app and create a model named *EmployeeModel* like so:
```python
class EmployeeModel(models.Model):
    name = models.CharField(max_length=50)
    department = models.CharField(max_length=50)
```
# 8. make migrations:
`python manage.py makemigrations`
# 9. migrate:
`python manage.py migrate`
# 9. Create superuser:
`python manage.py createsuperuser`
# 10. Register your model so that it shows up in the admin panel.
```python
# Register your models here.
admin.site.register(EmployeeModel)
```
# 11. Now create *views* in *views.py* file
```python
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

```
# 12. Create *urls* in *urls.py* file in **"api"** app. As we are using *viewsets* we'll have to use router to connect views with urls.
```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register("employees", views.EmployeeViewset, basename="employee")

urlpatterns = [
    path("", include(router.urls)),
]

```

# 13. Connect app *urlpatterns* to project urlpatterns using *include*
```python

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("api.urls")),
]

```