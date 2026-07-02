
from rest_framework.views import APIView

from rest_framework.response import Response

from rest_framework import status

from page.models import FIFA

from page.page_serializers.fifa import FIFASerializer

from django.shortcuts import get_object_or_404


class FIFAAPIView(APIView):


    # GET: Barcha mahsulotlar ro'yxati

    def get(self, request, *args, **kwargs):

        product_id = kwargs.get('pk', None)

        if product_id:

            product = get_object_or_404(FIFA, pk=product_id)

            serializer = FIFASerializer(product)

            return Response(serializer.data)

        else:

            products = FIFA.objects.all()

            serializer = FIFASerializer(products, many=True)

            return Response(serializer.data)


    # POST: Yangi mahsulot yaratish

    def post(self, request, *args, **kwargs):

        serializer = FIFASerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    # PUT: Mahsulotni to'liq yangilash

    def put(self, request, *args, **kwargs):

        product_id = kwargs.get('pk')

        product = get_object_or_404(FIFA, pk=product_id)

        serializer = FIFASerializer(product, data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    # PATCH: Mahsulotni qisman yangilash

    def patch(self, request, *args, **kwargs):

        product_id = kwargs.get('pk')

        product = get_object_or_404(FIFA, pk=product_id)

        serializer = FIFASerializer(product, data=request.data, partial=True)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    # DELETE: Mahsulotni o'chirish

    def delete(self, request, *args, **kwargs):

        product_id = kwargs.get('pk')

        product = get_object_or_404(FIFA, pk=product_id)

        product.delete()

        return Response({"message": "Mahsulot o‘chirildi."}, status=status.HTTP_204_NO_CONTENT)

