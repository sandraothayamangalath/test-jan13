from django.db import models

class Task(models.Model):
    STATUS_PENDING = 'Pending'
    STATUS_COMPLETED = 'Completed'

    STATUS_CHOICES = [
        (STATUS_PENDING, 'Pending'),
        (STATUS_COMPLETED, 'Completed'),
    ]

    title = models.CharField(max_length=255)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    

    

class employee(models.Model):
    name = models.CharField(max_length=100)
    tasks = models.ManyToManyField(Task, related_name='employees', blank=True)
   
    def __str__(self):
        return self.name