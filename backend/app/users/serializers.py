from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer

from .models import User


class UserDetailSerializer(FlexFieldsModelSerializer):

    class Meta:
        model = User
        fields = ['uuid', 'first_name', 'last_name', 'email', 'is_staff', 'created_at', 'updated_at']


class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ['uuid', 'first_name', 'last_name', 'email', 'password', 'is_staff', 'created_at', 'updated_at']
        extra_kwargs = {
            'is_staff': {'read_only': True},
        }
        
    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User.objects.create_user(password=password, **validated_data)
        return user

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        if password:
            instance.set_password(password)

        instance.save()
        return instance