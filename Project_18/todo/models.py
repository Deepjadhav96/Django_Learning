from django.db import models


class Task(models.Model):
    title = models.CharField()
    description = models.TextField(blank = True)
    complted = models.BooleanField(default = False)
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title