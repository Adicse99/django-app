from django.db import models

class patients(models.Model):

    patient_code = models.CharField(
        max_length=30,
        unique=True
    )

    name = models.CharField(
        max_length=200
    )

    age = models.IntegerField()

    gender = models.CharField(
        max_length=20
    )

    phone = models.CharField(
        max_length=20
    )

    email = models.EmailField()

    address = models.TextField()

    def __str__(self):
        return self.name