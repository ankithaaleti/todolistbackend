from django.db import models
class todolist(models.Model):
    sno=models.AutoField(primary_key=True)
    task=models.CharField(max_length=100)
    status=models.CharField(max_length=50)

# Create your models here.
