from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer

from .models import Interaction


class InteractionDetailSerializer(FlexFieldsModelSerializer):

    class Meta:
        model = Interaction
        fields = '__all__'
        expandable_fields = {
            'customer': ('app.customers.serializers.CustomerDetailSerializer',),
        }


class InteractionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Interaction
        fields = ['uuid', 'customer', 'type', 'date', 'created_at', 'updated_at']