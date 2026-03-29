from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer

from .models import Customer


class CustomerDetailSerializer(FlexFieldsModelSerializer):

    full_name = serializers.CharField(read_only=True)
    birthday = serializers.SerializerMethodField()
    last_interaction = serializers.SerializerMethodField()

    class Meta:
        model = Customer
        fields = [
            'uuid',
            'full_name',
            'company',
            'representative',
            'birthday',
            'last_interaction',
        ]
        expandable_fields = {
            'company': ('app.companies.serializers.CompanyDetailSerializer',),
            'representative': ('app.users.serializers.UserDetailSerializer',),
        }

    def get_birthday(self, obj):
        if not obj.birth_date:
            return None
        return obj.birth_date.strftime("%B %-d")

    def get_last_interaction(self, obj):
        if not obj.last_interaction_date:
            return None

        base = f"{obj.days_since_last_interaction} ago"

        if obj.last_interaction_type:
            return f"{base} ({obj.last_interaction_type})"

        return base

class CustomerSerializer(serializers.ModelSerializer):

    class Meta:
        model = Customer
        fields = [
            'uuid', 'first_name', 'last_name', 'birth_date',
            'company', 'representative', 'created_at', 'updated_at',
        ]