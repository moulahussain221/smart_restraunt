from django.db import models
from django.utils import timezone


class Task(models.Model):
    """Task model for storing todo items."""
    title = models.CharField(max_length=200, help_text="Enter task title")
    description = models.TextField(blank=True, help_text="Enter task description (optional)")
    completed = models.BooleanField(default=False, help_text="Mark task as completed")
    created_at = models.DateTimeField(auto_now_add=True, help_text="Date when task was created")
    updated_at = models.DateTimeField(auto_now=True, help_text="Date when task was last updated")
    due_date = models.DateTimeField(null=True, blank=True, help_text="Optional due date")

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Task'
        verbose_name_plural = 'Tasks'

    def __str__(self):
        return self.title

    @property
    def is_overdue(self):
        """Check if task is overdue."""
        if self.due_date and not self.completed:
            return timezone.now() > self.due_date
        return False

