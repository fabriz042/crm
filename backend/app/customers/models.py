from django.conf import settings
from django.db import models
from django.utils.timesince import timesince

from utils.django.models.base_model import BaseModel
from app.companies.models import Company


class Customer(BaseModel):

    first_name = models.CharField(
        verbose_name='first name',
        max_length=150,
    )

    last_name = models.CharField(
        verbose_name='last name',
        max_length=150,
    )

    birth_date = models.DateField(
        verbose_name='birth date',
        null=True,
        blank=True,
    )

    company = models.ForeignKey(
        Company,
        verbose_name='company',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='customers',
    )

    representative = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name='representative',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='customers',
    )

    last_interaction_date = models.DateTimeField(
        null=True,
        blank=True,
        db_index=True,
    )
    last_interaction_type = models.CharField(
        max_length=50,
        null=True,
        blank=True,
    )

    def __str__(self):
        return f'{self.first_name} {self.last_name}'

    class Meta(BaseModel.Meta):
        verbose_name = 'customer'
        verbose_name_plural = 'customers'
        indexes = [
            models.Index(fields=['birth_date']),
        ]

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def days_since_last_interaction(self):
        if not self.last_interaction_date:
            return None
        return timesince(self.last_interaction_date)