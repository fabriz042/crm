from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework import viewsets

from .models import Interaction
from .serializers import InteractionSerializer, InteractionDetailSerializer


class InteractionViewSet(viewsets.ModelViewSet):

    queryset = Interaction.objects.all()
    serializer_class = InteractionSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter, SearchFilter]
    ordering_fields = ['type', 'date', 'created_at']
    search_fields = ['type']

    serializer_map = {
        'list': InteractionDetailSerializer,
        'retrieve': InteractionDetailSerializer,
    }

    def get_serializer_class(self):
        return self.serializer_map.get(self.action, self.serializer_class)
