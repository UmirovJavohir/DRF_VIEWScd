from rest_framework.generics import ListAPIView,CreateAPIView
from page.models import Rent
from page.page_serializers.rent import RentListSerializer,RentCreateSerializer


class RentListAPIView(ListAPIView):
    queryset = Rent.objects.all()
    serializer_class = RentListSerializer

class RentCreateAPIView(CreateAPIView):
    queryset = Rent.objects.all()
    serializer_class = RentCreateSerializer