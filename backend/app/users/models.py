from django.contrib.auth.models import AbstractUser
from django.db import models

from utils.django.models.base_model import BaseModel


class User(AbstractUser, BaseModel):

    id = None
    username = None

    email = models.EmailField(
        verbose_name='email',
        unique=True,
    )

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.email

    class Meta(BaseModel.Meta):
        pass
