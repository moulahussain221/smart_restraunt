from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    """Form for creating and updating Task objects."""

    class Meta:
        model = Task
        fields = ['title', 'description', 'completed', 'due_date']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter task title'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter task description (optional)',
                'rows': 4
            }),
            'completed': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
            'due_date': forms.DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local'
            }),
        }

    def clean_title(self):
        """Validate that title is not empty."""
        title = self.cleaned_data.get('title')
        if not title or not title.strip():
            raise forms.ValidationError("Title cannot be empty.")
        return title.strip()

