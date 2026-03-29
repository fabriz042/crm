import uuid

from django.db import models


class BaseModel(models.Model):

    uuid = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )

    created_at = models.DateTimeField(
        verbose_name='created at',
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        verbose_name='updated at',
        auto_now=True,
    )

    class Meta:
        ordering = ['-created_at']
        abstract = True
