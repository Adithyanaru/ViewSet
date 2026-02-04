from django.db import models

# Create your models here.
class PersonDb(models.Model):
    Name=models.CharField(max_length=100)
    Place=models.CharField(max_length=100)
    Mobile=models.IntegerField()
    Email=models.EmailField(max_length=100)

    def __str__(self):
        return self.Name #This will return the Name of the person when the object is printed
