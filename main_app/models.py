from django.db import models

# Create your models here.

class Users(models.Model):
    class Role(models.TextChoices):
        ADMIN = "ADMIN", "admin"
        USER = "USER", "user"

    name = models.CharField(max_length=100)
    email = models.EmailField()
    role = models.CharField(max_length=50, choices=Role.choices)

    def __str__(self):
        return f"{self.name}, {self.role}"
