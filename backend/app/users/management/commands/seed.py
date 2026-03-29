import random
from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone
from django.db.models import OuterRef, Subquery

from app.users.factories import UserFactory
from app.companies.factories import CompanyFactory
from app.customers.factories import CustomerFactory
from app.customers.models import Customer
from app.interactions.models import Interaction, InteractionType


class Command(BaseCommand):
    help = 'Seed the database with fake data'

    USERS = 3
    COMPANIES = 20
    CUSTOMERS = 1000
    INTERACTIONS_PER_CUSTOMER = 500
    BATCH_SIZE = 5000

    def handle(self, *args, **options):
        self.stdout.write('Creating users...')
        users = UserFactory.create_batch(self.USERS)

        self.stdout.write('Creating companies...')
        companies = CompanyFactory.create_batch(self.COMPANIES)

        self.stdout.write('Creating customers...')
        customers = [
            CustomerFactory.create(
                company=random.choice(companies),
                representative=random.choice(users),
            )
            for _ in range(self.CUSTOMERS)
        ]

        total_interactions = self.CUSTOMERS * self.INTERACTIONS_PER_CUSTOMER
        self.stdout.write(f'Creating interactions ({total_interactions:,} total)...')

        batch = []
        created = 0

        for customer in customers:
            for _ in range(self.INTERACTIONS_PER_CUSTOMER):
                batch.append(Interaction(
                    customer=customer,
                    type=random.choice(InteractionType.values),
                    date=timezone.now() - timedelta(days=random.randint(0, 730)),
                ))

            if len(batch) >= self.BATCH_SIZE:
                Interaction.objects.bulk_create(batch)
                created += len(batch)
                self.stdout.write(f'  {created:,} / {total_interactions:,}')
                batch = []

        if batch:
            Interaction.objects.bulk_create(batch)
            created += len(batch)

        self.stdout.write('Updating denormalized fields...')

        latest = Interaction.objects.filter(
            customer=OuterRef('pk')
        ).order_by('-date')

        Customer.objects.update(
            last_interaction_date=Subquery(latest.values('date')[:1]),
            last_interaction_type=Subquery(latest.values('type')[:1]),
        )

        self.stdout.write(self.style.SUCCESS(
            f'Done! {self.USERS} users, {self.COMPANIES} companies, '
            f'{self.CUSTOMERS} customers, {created:,} interactions.'
        ))