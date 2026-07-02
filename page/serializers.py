from rest_framework import serializers
from .models import Blog, Car


class BlogSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = [
            'title',
            'content'
        ]

    def validate_title(self,attr):
        if attr == 'bugun':
            raise serializers.ValidationError("Bugun so'zodan foydalanish mumkin emas")
        return attr

class BlogListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields=[
            'id',
            'title',
            'content',
            'created_at'
        ]



