from django.db import models
from students.models import BaseClass
# Create your models here.


class Batch(BaseClass):

    name = models.CharField(max_length=25)


    class Meta:

        verbose_name = 'Batch'

        verbose_name_plural = 'Batchs'

    def __str__(self):
        
        return self.name
