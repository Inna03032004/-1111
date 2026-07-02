from django.db import models

class Section(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()

    def __str__(self):
        return self.title

class Characteristic(models.Model):
    number = models.IntegerField()
    name = models.CharField(max_length=255)
    format = models.CharField(max_length=50)
    data_source = models.CharField(max_length=255)

    def __str__(self):
        return f'{self.number} - {self.name}'
# Create your models here.
