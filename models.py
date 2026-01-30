from django.db import models

class Project(models.Model):
    image = models.ImageField(upload_to='projects/')
    name = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.name

