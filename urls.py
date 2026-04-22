from django.urls import path
from . import views
urlpatterns=[path('todolist/',views.Todolist.as_view()),
             path('editlist/<int:pk>/',views.modifylist.as_view()), 
             ]