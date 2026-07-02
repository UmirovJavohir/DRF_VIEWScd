from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from page.models import FIFA
from page.page_serializers.fifa import FIFASerializer

@api_view(['GET'])
def get_fifa(request):
    fifa=FIFA.objects.all()
    serializer=FIFASerializer(fifa,many=True).data
    return Response(serializer)


@api_view(["POST"])
def post_fifa(request):
    serializer=FIFASerializer(data=request.data)
    if serializer.is_valid(raise_exception=True):
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def retrieve_fifa(request,pk):
    fifa=FIFA.objects.get(pk=pk)
    serializer=FIFASerializer(fifa).data
    return Response(serializer)

@api_view(['PUT'])
def update_fifa(request,pk):
    fifa = FIFA.objects.get(pk=pk)
    serializer=FIFASerializer(data=request.data,instance=fifa)
    if serializer.is_valid(raise_exception=True):
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def delete_fifa(request,pk):
    fifa = FIFA.objects.get(pk=pk)
    fifa.delete()
    return Response({"message": "Mahsulot o‘chirildi."}, status=status.HTTP_204_NO_CONTENT)


