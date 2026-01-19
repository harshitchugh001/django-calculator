from django.db import models
from django.contrib.auth.models import User

class Calculation(models.Model):
    OPERATORS = (
        ('+', 'Addition'),
        ('-', 'Subtraction'),
        ('*', 'Multiplication'),
        ('/', 'Division'),
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='calculations'
    )
    num1 = models.FloatField()
    num2 = models.FloatField()
    operator = models.CharField(max_length=1, choices=OPERATORS)
    result = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}: {self.num1} {self.operator} {self.num2}"
