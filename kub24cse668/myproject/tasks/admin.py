from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """Admin configuration for Task model."""
    list_display = ['title', 'completed', 'created_at', 'updated_at', 'due_date']
    list_filter = ['completed', 'created_at', 'due_date']
    search_fields = ['title', 'description']
    list_editable = ['completed']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Task Information', {
            'fields': ('title', 'description', 'due_date')
        }),
        ('Status', {
            'fields': ('completed', 'created_at', 'updated_at')
        }),
    )

