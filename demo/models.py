from django.db import models

# Create your models here.
class SampleModel(models.Model):
    name = models.CharField(max_length=100, null=False, blank=False)
    email_id = models.EmailField(max_length=254, null=False, blank=False)
    age = models.IntegerField(null=False, blank=False)
    gender = models.CharField(null=False, blank=False)
    password = models.CharField(max_length=100, null=False, blank=False)
    confirm_password = models.CharField(max_length=100, null=False, blank=False)



def __str__(self):
    return self.name