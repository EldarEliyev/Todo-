from django.db import models
from django.utils import timezone


class Task(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(null=True,  blank=True)
    is_active = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deadline = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.title

class Like(models.Model):
    task = models.ForeignKey(Task,  on_delete=models.CASCADE,  related_name="task_likes")

    def __str__(self):
        return str(self.task)
    
    