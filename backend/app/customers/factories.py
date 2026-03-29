import factory

from .models import Customer
from app.companies.factories import CompanyFactory
from app.users.factories import UserFactory


class CustomerFactory(factory.django.DjangoModelFactory):

    class Meta:
        model = Customer

    first_name = factory.Faker('first_name')
    last_name = factory.Faker('last_name')
    birth_date = factory.Faker('date_of_birth', minimum_age=18, maximum_age=80)
    company = factory.SubFactory(CompanyFactory)
    representative = factory.SubFactory(UserFactory)
