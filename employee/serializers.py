from rest_framework import serializers


class EmployeeSerializers(serializers.Serializer):
    emp_name=serializers.CharField()
    emp_age=serializers.IntegerField()
    emp_designation=serializers.CharField()
    emp_salary=serializers.DecimalField(max_digits=10,decimal_places=5)