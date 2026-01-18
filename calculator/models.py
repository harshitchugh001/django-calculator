from django.db import models

# Create your models here.

class Calculation(models.Model):
    OPERATORS = (
        ('+', 'Addition'),
        ('-', 'Subtraction'),
        ('*', 'Multiplication'),
        ('/', 'Division'),
    )

    num1 = models.FloatField()
    num2 = models.FloatField()
    operator = models.CharField(max_length=1, choices=OPERATORS)
    result = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.num1} {self.operator} {self.num2} = {self.result}"
