from rest_framework import serializers

from page.models import FIFA


class FIFASerializer(serializers.ModelSerializer):
    class Meta:
        model=FIFA
        fields=[
            'id',
            'title',
            'team_count',
            'address'
        ]
        extra_kwargs={
            'read_only':'id'
        }