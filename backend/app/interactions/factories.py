import random

import factory
from django.utils import timezone
from datetime import timedelta

from .models import Interaction, InteractionType
from app.customers.factories import CustomerFactory


class InteractionFactory(factory.django.DjangoModelFactory):

    class Meta:
        model = Interaction

    customer = factory.SubFactory(CustomerFactory)
    type = factory.LazyFunction(lambda: random.choice(InteractionType.values))
    date = factory.LazyFunction(
        lambda: timezone.now() - timedelta(days=random.randint(0, 730))
    )
