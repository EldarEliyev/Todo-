from django.shortcuts import render, redirect, get_object_or_404
from.models  import Task
from.forms import TaskForm
from.tasks import send_created_task_email

def task_list(request):
    tasks = Task.objects.all()
    return render(request,  "task_list.html",  {"tasks": tasks})

def create_task(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save()
            send_created_task_email.delay(task.title)
            return redirect("task_list")
    else:
        form = TaskForm()
    return render(request,  "create_task.html",   {"form":  form})


def update_task(request,  pk):
    task = get_object_or_404(Task,  pk=pk)
    if request.method == "POST":
        form = TaskForm(request.POST,  instance=task)
        if form.is_valid():
            form.save()
            return redirect("task_list")
    else:
        form = TaskForm(instance=task)
    return render(request,  "update_task.html")

def delete_task(request, pk):
    task = get_object_or_404(Task,  pk=pk)
    if request.method == "POST":
        task.delete()
        return redirect("task_list")
    return render(request,  "delete_task.html",   {"task": task})