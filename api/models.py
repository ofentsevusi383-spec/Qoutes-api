from django.db import models

class Quote(models.Model):
    name = models.CharField(max_length=100)
    quotes = models.TextField()

    def __str__(self):
        return self.name
