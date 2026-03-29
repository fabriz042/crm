from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer

from .models import Company


class CompanyDetailSerializer(FlexFieldsModelSerializer):

    class Meta:
        model = Company
        fields = '__all__'


class CompanySerializer(serializers.ModelSerializer):

    class Meta:
        model = Company
        fields = ['uuid', 'name', 'created_at', 'updated_at']