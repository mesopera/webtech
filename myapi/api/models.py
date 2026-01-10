
# Create your models here.
from django.db import models

class Message(models.Model):
    name = models.CharField(max_length=50)
    text = models.CharField(max_length=200)

    def __str__(self):
        return self.name
