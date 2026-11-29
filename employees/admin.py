from django.contrib import admin
from .models import Department, Employee


admin.site.register(Department)
admin.site.register(Employee)

"""
annotate --> attach calculated field to the object return by queryset

from django.db.models import Count, Avg, Sum, Max, Min

depts = Department.objects.annotate(avg_salary=Avg('employees__salary'))

depts = Department.objects.annotate(
    total_salary = Sum('employees__salary'),
    total_employee = Count('employees'),
    avg_salary = Avg('employees__salary'),
    highest_salary = Max('employees__salary'),
    lowest_salary = Min('employees__salary')
)

aggregate() -> Single summary for the entire queryset

emp = Employee.objects.aggregate(avg_salary = Avg('salary'))

Find departments having more than 2 employees.
depts = Department.objects.annotate(total_employee=Count('employees')).filter(total_employee__lt=2)

Find the total salary paid by each department.
depts = Department.objects.annotate(total_salary=Sum('employees__salary'))

Find employees whose salary is greater than the overall average employee salary.
emps = Employee.objects.annotate(avg_salary=Avg('salary')).filter(salary__gt=F('avg_salary'))

avg = Employee.objects.aggregate(avg=Avg('salary'))['avg']
emps = Employee.objects.filter(salary__gt=avg)

"""