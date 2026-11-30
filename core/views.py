from django.shortcuts import render,redirect
from .models import Task
def index(request):
    tasks=Task.objects.all()
    completed=Task.objects.filter(is_completed=True).count()
    pending=Task.objects.filter(is_completed=False).count()
    return render(request,'index.html',{'tasks':tasks,'pending':pending,'completed':completed})
def add_task(request,title):
    task=Task(task_title=title)
    task.save()
    return redirect('index')
def complete_task(request,id):
    task=Task.objects.get(id=id)
    task.is_completed=True
    task.save()
    return redirect('index')
def delete_task(request,id):
    task=Task.objects.get(id=id)
    return redirect('index')