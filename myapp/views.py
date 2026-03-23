from django.shortcuts import render, redirect, get_object_or_404
from .models import taskModelClass
from .forms import taskFormClass

# Create your views here.

def tasklanding(request):
    return render (request,"taskslanding.html")

def viewTask(request):    
    data = taskModelClass.objects.all()
    return render(request, "tasksview.html", {'taskModelClass':data})

def addTask(request):
    if request.method == 'POST':
        form = taskFormClass(request.POST)

        if form.is_valid:
            form.save()
            return redirect("taskslanding")
    else:
        form=taskFormClass()
    return render(request,'addTask.html', {'form':form})


def deleteTask(request, id):
    deleteRecordObject=get_object_or_404(taskModelClass,id=id)
    if request.method == 'POST':
        deleteRecordObject.delete()
        return redirect('tasksview')
    return render(request, 'deleteTask.html', {'deleteRecordObject':deleteRecordObject})  
    
def toggleTaskStatus(request , id):
    updateRecordObject = get_object_or_404 (taskModelClass, id=id)    

    updateRecordObject.is_completed = not updateRecordObject.is_completed
    
    updateRecordObject.save()
    return redirect('tasksview')
    
