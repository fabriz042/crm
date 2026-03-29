from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework import viewsets

from .filters import CustomerFilterSet
from .models import Customer
from .serializers import CustomerSerializer, CustomerDetailSerializer


class CustomerViewSet(viewsets.ModelViewSet):

    serializer_class = CustomerSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter, SearchFilter]
    filterset_class = CustomerFilterSet

    ordering_fields = [
        'first_name',
        'last_name',
        'birth_date',
        'company__name',
        'last_interaction_date',
    ]

    ordering = ['-last_interaction_date']

    search_fields = ['first_name', 'last_name']

    serializer_map = {
        'list': CustomerDetailSerializer,
        'retrieve': CustomerDetailSerializer,
    }

    def get_queryset(self):
        return Customer.objects.select_related(
            'company', 'representative'
        )

    def get_serializer_class(self):
        return self.serializer_map.get(self.action, self.serializer_class)