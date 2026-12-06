from django.db import models

class StudentInfo(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(unique = True)
    city = models.CharField(max_length=100, default='Unknown')