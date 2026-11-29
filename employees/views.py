from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Department, Employee
from .serializers import DepartmentSerializer, EmployeeSerializer
from django.core.cache import cache
from cache_keys import EMPLOYEE_CACHE_TIMEOUT, EMPLOYEE_LIST_CACHE_KEY
from rest_framework.pagination import PageNumberPagination


@api_view(['GET', 'POST'])
def department_list(request):
    if request.method == 'GET':
        departments = Department.objects.all()

        serializer = DepartmentSerializer(departments, many=True)

        return Response(serializer.data)
    elif request.method == "POST":
        serializer = DepartmentSerializer(data=request.data)
        print(serializer)
        print(type(serializer))

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET", "PUT", "PATCH", "DELETE"])
def department_details(request, pk):
    try:
        department = Department.objects.get(id=pk)
    except Department.DoesNotExist:
        return Response(
            {"error": "Department not found."},
            status=status.HTTP_404_NOT_FOUND
        )

    # Retrieve single department
    if request.method == "GET":
        serilaizer = DepartmentSerializer(department)
        return Response(serilaizer.data)

    # Complete update
    elif request.method == "PUT":
        serializer = DepartmentSerializer(
            department,
            data=request.data
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(
            serializer.errors,
            status = status.HTTP_400_BAD_REQUEST
        )
    elif request.method == "PATCH":
        serializer = DepartmentSerializer(
            department,
            data = request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(
            serializer.errors,
            status = status.HTTP_400_BAD_REQUEST
        )
    elif request.method == "DELETE":
        department.delete()

        return Response(
            {"message": "Department deleted successfully."},
            status = status.HTTP_204_NO_CONTENT
        )


@api_view(["GET", "POST"])
def employee_list(request):
    if request.method == "GET":
        employees = Employee.objects.all()

        serializer = EmployeeSerializer(employees, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)


        # 1. Check redis first
        # cached_employees = cache.get(EMPLOYEE_LIST_CACHE_KEY, 0)

        # if cached_employees is not None:
        #     print("REDIS CACHE HIT")
        #     return Response(
        #         cached_employees,
        #         status=status.HTTP_200_OK
        #     )

        # 2. Fetch from database
        # employees = Employee.objects.all().order_by("id")

        # paginator = PageNumberPagination()

        # page = paginator.paginate_queryset(
        #     employees,
        #     request
        # )

        # # 3. Serialize the data
        # serializer = EmployeeSerializer(page, many=True)

        # response = paginator.get_paginated_response(serializer.data)

        # # 4. Set to redis
        # # cache.set(EMPLOYEE_LIST_CACHE_KEY, value=serializer.data, timeout=60)

        # return response
        # employees = Employee.objects.all().order_by("id")
        # paginator = PageNumberPagination()
        # page = paginator.paginate_queryset(
        #     employees,
        #     request
        # )
        # serializer = EmployeeSerializer(page, many=True)
        # return paginator.get_paginated_response(serializer.data)
    elif request.method == "POST":
        serilaizer = EmployeeSerializer(data=request.data)

        if serilaizer.is_valid():
            serilaizer.save()
            return Response(serilaizer.data, status=status.HTTP_201_CREATED)
        return Response(serilaizer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET", "PUT", "PATCH", "DELETE"])
def employee_details(request, pk):
    try:
        employee = Employee.objects.get(id=pk)
    except Employee.DoesNotExist:
        return Response(
            {"error": "Employee does not exist."},
            status = status.HTTP_400_BAD_REQUEST
        )

    if request.method == "GET":
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data)
    elif request.method == "PUT":
        serializer = EmployeeSerializer(
            employee,
            data = request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    elif request.method == "PATCH":
        serializer = EmployeeSerializer(
            employee,
            data = request.data,
            partial = True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(
            serializer.errors,
            status = status.HTTP_400_BAD_REQUEST
        )
    elif request.method == "DELETE":
        employee.delete()
        return Response(
            {"message": "Employee deleted successfully."},
            status=status.HTTP_204_NO_CONTENT
        )
    