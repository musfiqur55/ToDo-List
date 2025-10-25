from django.db import models
from django.utils import timezone

class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null = True)
    created_At = models.DateTimeField(default=timezone.now)
    due_date = models.DateField(blank=True, null=True)
    completed = models.BooleanField(default=False)
    priority = models.CharField(max_length=10, choices=[('Low', 'Low'),
                                                        ('Medium','Medium'),
                                                        ('High','High')], default= 'Medium')
    def __str__(self):
        return self.title