from rest_framework import serializers
from page.models import Car

class CarListSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField(max_length=200)
    price = serializers.IntegerField()

class CarCreateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=200)
    price = serializers.IntegerField()

    def create(self, validated_data):
        title = self.validated_data.get('title')
        price = self.validated_data.get('price')
        return Car.objects.create(
            title = title,
            price = price+(price*15)/100
        )

    def update(self, instance, validated_data):
        instance.title = self.validated_data.get('title',instance.title)
        instance.price = self.validated_data.get('price',instance.price)
        instance.save()
        return instance

    def validate_price(self,attr):
        if attr<0:
            raise serializers.ValidationError("Musbat son bo'lishi kerak!")
        return attr



class CarRetrieveDestroySerializer(serializers.Serializer):
    id = serializers.IntegerField()