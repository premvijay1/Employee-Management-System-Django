from django.db import models

class Employee(models.Model):

    employee_id = models.CharField(
        max_length=20,
        unique=True
    )

    name = models.CharField(max_length=100)

    age = models.PositiveIntegerField()

    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def _str_(self):
        return self.name
