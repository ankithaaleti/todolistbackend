from django.shortcuts import render
from django.shortcuts import render
from .serializer import todolistserializer
from rest_framework.views import APIView
from rest_framework.response import Response
from . models import todolist
from rest_framework.status import HTTP_201_CREATED,HTTP_400_BAD_REQUEST,HTTP_200_OK
# Create your views here.
class Todolist(APIView):
    def get(self,request):
        td=todolist.objects.all()
        td_obj=todolistserializer(td,many=True)
        return Response(td_obj.data)
    def post(self,request):
        td_obj=todolistserializer(data=request.data)
        if td_obj.is_valid()==True:
            td_obj.save()
            return Response(status=HTTP_200_OK)
        else:
            return Response(td_obj.errors,status=HTTP_400_BAD_REQUEST)
class modifylist(APIView):
    def put(self,request,pk):
        td=todolist.objects.get(sno=pk)
        td_obj=todolistserializer(td,data=request.data)
        if td_obj.is_valid()==True:
            td_obj.save()
            return Response(status=HTTP_200_OK)
        else:
            return Response(td_obj.errors,status=HTTP_400_BAD_REQUEST) 
    def delete(self,request,pk):
        td=todolist.objects.get(sno=pk)
        td.delete()
        return Response(status=HTTP_200_OK)