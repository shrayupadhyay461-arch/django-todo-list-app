from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods, require_POST

from .forms import TaskForm
from .models import Task


def task_list(request):
    """Home page: show every task."""
    tasks = Task.objects.all()
    return render(request, "tasks/task_list.html", {"tasks": tasks})


@require_http_methods(["GET", "POST"])
def task_create(request):
    """GET shows an empty form; POST validates and saves a new task."""
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save()
            messages.success(request, f'Task "{task.title}" added.')
            return redirect("task_list")
    else:
        form = TaskForm()
    return render(request, "tasks/task_form.html", {"form": form, "is_edit": False})


@require_http_methods(["GET", "POST"])
def task_update(request, pk):
    """GET shows the form pre-filled; POST saves the changes."""
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, f'Task "{task.title}" updated.')
            return redirect("task_list")
    else:
        form = TaskForm(instance=task)
    return render(
        request, "tasks/task_form.html", {"form": form, "is_edit": True, "task": task}
    )


@require_POST
def task_toggle(request, pk):
    """Flip a task between completed and pending. POST only."""
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    state = "completed" if task.completed else "pending"
    messages.info(request, f'Task "{task.title}" marked as {state}.')
    return redirect("task_list")


@require_http_methods(["GET", "POST"])
def task_delete(request, pk):
    """GET shows a confirmation page; POST actually deletes."""
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        title = task.title
        task.delete()
        messages.warning(request, f'Task "{title}" deleted.')
        return redirect("task_list")
    return render(request, "tasks/task_confirm_delete.html", {"task": task})
