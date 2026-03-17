from django.db import models

# Create your models here
from django.contrib.auth.models import User

class Message(models.Model):
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name="sender_name")
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name="receiver_name")
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sender} - {self.receiver}"