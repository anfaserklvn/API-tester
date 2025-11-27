from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view,APIView
from employee.models import Employee
from employee.serializers import EmployeeSerializers
# Create your views here.


@api_view(["GET","POST","PUT","DELETE"])
def IndexView(request):
    if request.method=="GET":
        return Response({"data":"First API Response"},status=status.HTTP_200_OK)
    elif request.method=="POST":
        print(request.data)
        print(type(request.data))
        return Response({"data":"First POST Response"},status=status.HTTP_200_OK)
    elif request.method=="PUT":
        return Response({"data":"First PUT Response"},status=status.HTTP_200_OK)
    elif request.method=="DELETE":
        return Response({"data":"First DELETE Response"},status=status.HTTP_200_OK)
    


dept=[
    {"id":1,"name":"Accounts","emp_count":4},
    {"id":2,"name":"sales","emp_count":2},
    {"id":3,"name":"IT","emp_count":8},

]


class DepartmentView(APIView):
    def get(self,request,*args,**kwargs):
        return Response(data=dept)
    
    def post(self,request,*args,**kwargs):
        print(request.data)
        dept.append(request.data)
        return Response(data=dept)
    

class DepartmentSpecificView(APIView):
    def get(self,request,*args,**kwargs):
        id=kwargs.get("id")
        item=[ i for i in dept if i['id']==id].pop()
        return Response(data=item) 
    
    def delete(self,request,*args,**kwargs):
        id=kwargs.get("id")
        items=[ i for i in dept if i['id']!=id]
        return Response(data=items) 
 
# ----------------------------------------------------------------------


class EmployeeView(APIView):
    def post(self,request,*args,**kwargs):
        dser=EmployeeSerializers(data=request.data)
        if dser.is_valid():
            nm=dser.validated_data.get('emp_name')
            ag=dser.validated_data.get('emp_age')
            desig=dser.validated_data.get('emp_designation')
            sal=dser.validated_data.get('emp_salary')
            Employee.objects.create(name=nm,age=ag,designation=desig,salary=sal)
            return Response(data=dser.data)
        print(dser.errors)
        return Response({"msg":"Adding Employee Failed!"})
    def get(self,request,*args,**kwargs):
        qs=Employee.objects.all()
        dt=[{"emp_name":i.name,"emp_age":i.age,"emp_designation":i.designation,"emp_salary":i.salary} for i in qs]
        ser=EmployeeSerializers(dt,many=True)
        return Response(data=ser.data)
    
class SpecificEmployee(APIView):
    def get(self,request,*args,**Kwargs):
        id=Kwargs.get('id')
        emp=Employee.objects.get(id=id)
        ser=EmployeeSerializers({"emp_name":emp.name,"emp_age":emp.age,"emp_designation":emp.designation,"emp_salary":emp.salary})
        return Response(data=ser.data)
    def delete(self,request,*args,**kwargs):
        id=kwargs.get('id')
        emp=Employee.objects.get(id=id)
        emp.delete()
        return Response({"msg":"Deleted!"})