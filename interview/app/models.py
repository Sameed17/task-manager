from django.db import models
from django.contrib.auth.models import User
from django.conf import settings

# Create your models here.
class Project(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='+')
    members = models.ManyToManyField(User, blank=True, related_name='+')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Task(models.Model):
    class Status(models.TextChoices):
        TODO = "T", "TODO"
        IN_PROGRESS = "I", "IN_PROGRESS"
        COMPLETED = "C", "COMPLETED"
    class Priority(models.TextChoices):
        LOW = "L", "LOW"
        MEDIUM = "M", "MEDIUM"
        HIGH = "H", "HIGH"


    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()
    status = models.CharField(max_length=1, choices=Status.choices, default=Status.TODO)
    priority = models.CharField(max_length=1, choices=Priority.choices, default=Priority.LOW)
    assigned_to = models.ForeignKey(User, blank=True, null=True, on_delete=models.SET_NULL, related_name='+')
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='+')
    due_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
