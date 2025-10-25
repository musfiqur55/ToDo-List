from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from django.db.models import Q

def task_list(request):
    search = request.GET.get('search')
    filter_priority = request.GET.get('priority')
    order = request.GET.get('order')
    tasks = Task.objects.all()
    
    if search:
        tasks = tasks.filter(Q(title_icontains = search) | Q(description_icontains = search))
    
    if filter_priority and filter_priority != "All":
        tasks = tasks.filter(priority = filter_priority)
    
    if order == "Newest":
        tasks = tasks.order_by('-created_At')
    elif order == "Oldest":
        tasks = tasks.order_by('created_At')
    elif order == "Due Soon":
        tasks = tasks.order_by('due_date')
    
    total_tasks = tasks.count()
    
    complete_tasks = tasks.count()
    
    context = {
        'tasks' : tasks,
        'search' : search or '',
        'filter_priority': filter_priority or 'All',
        'order': order or '',
        'total_tasks': total_tasks,
        'completed_tasks': complete_tasks
    }
    
    return render(request, 'task_list.html', context)


def add_task(request):
    if request.method == 'POST':
        title = request.POST['title']
        description = request.POST['description']
        due_date = request.POST['due_date']
        priority = request.POST['priority']
        Task.objects.create(title = title, description = description, due_date = due_date, priority = priority)
        
        return redirect('task_list')
    
    return render(request, 'add_task.html')

def edit_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.title = request.POST['title']
        task.description = request.POST.get('description')
        task.due_date = request.POST.get('due_date')
        task.priority = request.POST.get('priority')
        task.save()
        
        return redirect('task_list')
    
    return render(request,'edit_task.html', {'task':task})

def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('task_list')

def toggle_task(request, pk):
    task = get_object_or_404(Task, pk = pk)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')
