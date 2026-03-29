from django.db import models

from utils.django.models.base_model import BaseModel


class Company(BaseModel):

    name = models.CharField(
        verbose_name='name',
        max_length=255,
    )

    def __str__(self):
        return self.name

    class Meta(BaseModel.Meta):
        verbose_name = 'company'
        verbose_name_plural = 'companies'
