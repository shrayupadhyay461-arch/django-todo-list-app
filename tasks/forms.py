from django import forms

from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title", "description"]
        widgets = {
            "title": forms.TextInput(
                attrs={"placeholder": "What do you need to do?", "autofocus": True}
            ),
            "description": forms.Textarea(
                attrs={"placeholder": "Add some details (optional)", "rows": 4}
            ),
        }

    def clean_title(self):
        title = self.cleaned_data["title"].strip()
        if not title:
            raise forms.ValidationError("Task title cannot be empty.")
        return title
