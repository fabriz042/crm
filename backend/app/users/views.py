from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework import viewsets

from .serializers import UserSerializer, UserDetailSerializer
from .models import User


class UserViewSet(viewsets.ModelViewSet):

    queryset = User.objects.all()
    serializer_class = UserSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter, SearchFilter]
    ordering_fields = ['email', 'name', 'created_at']
    search_fields = ['email', 'name']

    serializer_map = {
        'list': UserDetailSerializer,
        'retrieve': UserDetailSerializer,
    }

    def get_serializer_class(self):
        return self.serializer_map.get(self.action, self.serializer_class)
