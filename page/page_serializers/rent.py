from rest_framework import serializers
from page.models import Rent


class RentListSerializer(serializers.ModelSerializer):
    car_title = serializers.CharField(source='car_id.title',read_only=True)
    car_price = serializers.CharField(source='car_id.price',read_only=True)
    total_price = serializers.SerializerMethodField()
    class Meta:
        model = Rent
        fields = [
            'id',
            'username',
            'car_id',
            'duration',
            'car_title',
            'car_price',
            'total_price',
            'created_at',
            'updated_at',
        ]

    def total_price(self,obj):
        return obj.car_id.price * obj.duration

class RentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rent
        fields = [
            'username',
            'car_id',
            'duration',
        ]