from django.db import models

# Create your models here.
class patients(models.Model):
    id = models.IntegerField(primary_key=True, unique=True)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    disease = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    uploaded_file = models.FileField(upload_to='documents/%Y/%m/%d/')

    def __str__(self):
        return self.name

