from django.db import models


class Task(models.Model):
    """A single to-do item."""

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        # Pending tasks first, newest at the top within each group
        ordering = ["completed", "-created_at"]

    def __str__(self):
        return self.title
