from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class RoleChoices(models.TextChoices):

    ADMIN = 'Admin','Admin'

    STUDENT = 'Student','Student'

    TRAINER = 'Trainer','Trainer'

    SALES = 'Sales','Sales'

    ACADEMIC_COUNCELLOR = 'Academic Councellor','Academic Councellor'


class Profile(AbstractUser):

    role = models.CharField(max_length=25,choices=RoleChoices.choices)

    class Meta :

        verbose_name = 'Profiles'

        verbose_name_plural = 'profiles'

    def __str__(self):

        return self.username