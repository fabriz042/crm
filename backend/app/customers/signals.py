from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db.models import Q

from backend.app.customers.models import Customer
from backend.app.interactions.models import Interaction


@receiver(post_save, sender=Interaction)
def update_last_interaction(sender, instance, created, **kwargs):
    if not created:
        return

    Customer.objects.filter(
        pk=instance.customer_id,
    ).filter(
        Q(last_interaction_date__lt=instance.date) |
        Q(last_interaction_date__isnull=True)
    ).update(
        last_interaction_date=instance.date,
        last_interaction_type=instance.type,
    )