
from django.contrib import admin
from django.urls import path, include
from .import views

urlpatterns = [
    path("taskslanding", views.tasklanding,         name = "taskslanding"),
    path("tasksview",    views.viewTask,            name = "tasksview"),
    path("addTask",      views.addTask,             name = "addTask" ),
    path("deleteTask/<int:id>",views.deleteTask,    name = "deleteTask" ),
    path("toggleTaskStatus/<int:id>",views.toggleTaskStatus,    name = "toggleTaskStatus" )
]
