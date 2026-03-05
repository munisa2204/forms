from django.contrib.auth.models import User
from django.db import models

class Feedback(models.Model):
    name = models.CharField(max_length=25)
    email = models.EmailField(unique=True)
    question = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    answered_by = models.ForeignKey(User, on_delete=models.CASCADE,null=True,blank=True)
    is_active = models.BooleanField(default=True)
    answer = models.TextField(null=True,blank=True)

    def __str__(self):
        return self.name
