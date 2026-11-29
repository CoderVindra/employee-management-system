from rest_framework import serializers
from .models import Department, Employee


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = "__all__"

    def validate_name(self, value):
        if len(value) < 3:
            raise serializers.ValidationError(
                "Department name must be atleast 3 chars."
            )
        return value

    def validate_location(self, value):
        if len(value) < 2:
            raise serializers.ValidationError(
                "Location must be of atleast 2 charecters."
            )
        return value


class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = "__all__"

