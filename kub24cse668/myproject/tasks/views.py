from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Task
from .forms import TaskForm


class TaskListView(ListView):
    """Display list of all tasks."""
    model = Task
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'
    paginate_by = 10

    def get_queryset(self):
        """Filter tasks based on request parameters."""
        queryset = Task.objects.all()
        
        # Filter by completion status
        filter_status = self.request.GET.get('filter')
        if filter_status == 'completed':
            queryset = queryset.filter(completed=True)
        elif filter_status == 'pending':
            queryset = queryset.filter(completed=False)
        
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filter'] = self.request.GET.get('filter', '')
        context['total_tasks'] = Task.objects.count()
        context['completed_tasks'] = Task.objects.filter(completed=True).count()
        context['pending_tasks'] = Task.objects.filter(completed=False).count()
        return context


class TaskCreateView(CreateView):
    """Create a new task."""
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'
    success_url = reverse_lazy('task_list')

    def form_valid(self, form):
        messages.success(self.request, 'Task created successfully!')
        return super().form_valid(form)


class TaskUpdateView(UpdateView):
    """Update an existing task."""
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'

    def get_success_url(self):
        return reverse_lazy('task_list')

    def form_valid(self, form):
        messages.success(self.request, 'Task updated successfully!')
        return super().form_valid(form)


class TaskDeleteView(DeleteView):
    """Delete a task."""
    model = Task
    template_name = 'tasks/task_confirm_delete.html'
    success_url = reverse_lazy('task_list')

    def form_valid(self, form):
        messages.success(self.request, 'Task deleted successfully!')
        return super().form_valid(form)


def toggle_task(request, pk):
    """Toggle task completion status."""
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    messages.success(request, f'Task "{task.title}" marked as {"completed" if task.completed else "pending"}!')
    return redirect('task_list')

