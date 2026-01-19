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
        null=True,
        blank=True,
        related_name='calculations'
    )

    session_key = models.CharField(
        max_length=40,
        null=True,
        blank=True
    )

    num1 = models.FloatField()
    num2 = models.FloatField()
    operator = models.CharField(max_length=1, choices=OPERATORS)
    result = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if self.user:
            return f"{self.user.username}: {self.num1} {self.operator} {self.num2}"
        return f"Guest({self.session_key}): {self.num1} {self.operator} {self.num2}"
