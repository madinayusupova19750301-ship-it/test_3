from django.shortcuts import render
from rest_framework.decorators import api_view , permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from .models import Apartment , Block , Object
from .serializers import ApartmentSerializer ,BlockSerializer ,ObjectSerializer
from rest_framework import status


@api_view(['GET'])
@permission_classes([AllowAny])
def apartments_list(request):
    apartments = Apartment.objects.all()
    serializer = ApartmentSerializer(apartments, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def apartment_detail(request,pk):
    apartments = Apartment.objects.get(pk=pk)
    serializer = ApartmentSerializer(apartments)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAdminUser])
def apartment_create(request):
    serializer = ApartmentSerializer(data=request.data)
    if serializer.is_valid():
        
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
@permission_classes([IsAdminUser])
def apartment_put(request,pk):
    apartment = Apartment.objects.get(pk=pk)
    serializer = ApartmentSerializer(data=request.data,instance=apartment)
    if serializer.is_valid():
        serializer.save()
    return Response(serializer.data,)


@api_view(['DELETE'])
@permission_classes([IsAdminUser])
def apartment_delete(request,pk):
    apartment = Apartment.objects.get(pk=pk)
    apartment.delete()
    return Response({"message":"No content"})


@api_view(['GET'])
@permission_classes([AllowAny])
def block_list(request):
    blocks = Block.objects.all()
    serializer = BlockSerializer(blocks, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def block_detail(request,pk):
    block = Block.objects.get(pk=pk)
    serializer = BlockSerializer(block)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAdminUser])
def block_create(request):
    serializer = BlockSerializer(data=request.data)
    if serializer.is_valid():

        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
@permission_classes([IsAdminUser])
def block_put(request,pk):
    block = Block.objects.get(pk=pk)
    serializer = BlockSerializer(data=request.data,instance=block)
    if serializer.is_valid():
        serializer.save()
    return Response(serializer.data,)


@api_view(['DELETE'])
@permission_classes([IsAdminUser])
def block_delete(request,pk):
    block = Block.objects.get(pk=pk)
    block.delete()
    return Response({"message":"No content"})


@api_view(['GET'])
@permission_classes([AllowAny])
def object_list(request):
    objects = Object.objects.all()
    serializer = ObjectSerializer(objects, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def object_detail(request,pk):
    Object = Object.objects.get(pk=pk)
    serializer = ObjectSerializer(Object)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAdminUser])
def object_create(request):
    serializer = ObjectSerializer(data=request.data)
    if serializer.is_valid():
        
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
@permission_classes([IsAdminUser])
def object_put(request,pk):
    object = Object.objects.get(pk=pk)
    serializer = ObjectSerializer(data=request.data,instance=object)
    if serializer.is_valid():
        serializer.save()
    return Response(serializer.data,)


@api_view(['DELETE'])
@permission_classes([IsAdminUser])
def object_delete(request,pk):
    object = Object.objects.get(pk=pk)
    object.delete()
    return Response({"message":"No content"})