from django.db import models

from utils.django.models.base_model import BaseModel
from app.customers.models import Customer


class InteractionType(models.TextChoices):
    CALL = 'Call', 'Call'
    EMAIL = 'Email', 'Email'
    SMS = 'SMS', 'SMS'
    FACEBOOK = 'Facebook', 'Facebook'
    MEETING = 'Meeting', 'Meeting'
    NOTE = 'Note', 'Note'


class Interaction(BaseModel):

    customer = models.ForeignKey(
        Customer,
        verbose_name='customer',
        on_delete=models.CASCADE,
        related_name='interactions',
    )

    type = models.CharField(
        verbose_name='type',
        max_length=50,
        choices=InteractionType.choices,
    )

    date = models.DateTimeField(
        verbose_name='date',
    )

    def __str__(self):
        return f'{self.type} - {self.customer}'

    class Meta(BaseModel.Meta):
        verbose_name = 'interaction'
        verbose_name_plural = 'interactions'
        indexes = [
            models.Index(fields=['customer', '-date']),
            models.Index(fields=['date']),
        ]
