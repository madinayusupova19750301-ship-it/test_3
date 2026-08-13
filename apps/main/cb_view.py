from .models import Apartment , Block , Object
from .serializers import ApartmentSerializer , BlockSerializer , ObjectSerializer
from rest_framework.generics import (
    ListCreateAPIView , RetrieveUpdateDestroyAPIView
)

class ApartmentListCreateView(ListCreateAPIView):
    serializer_class = ApartmentSerializer
    queryset = Apartment.objects.all()


class ApartmentRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    serializer_class = ApartmentSerializer
    queryset = Apartment.objects.all()


class BlockListCreateView(ListCreateAPIView):
    serializer_class = BlockSerializer
    queryset = Block.objects.all()


class BlockRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    serializer_class = BlockSerializer
    queryset = Block.objects.all()


class ObjectListCreateView(ListCreateAPIView):
    serializer_class = ObjectSerializer
    queryset = Object.objects.all()


class ObjectRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    serializer_class = ObjectSerializer
    queryset = Object.objects.all()
