from rest_framework import serializers
from .models import CafeItem


class CafeItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CafeItem
        fields = [
            'id',
            'name',
            'price',
            'category',
            'description',
            'is_available',
        ]