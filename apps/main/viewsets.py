from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet
from .models import Apartment, Block, Object
from rest_framework.filters import OrderingFilter, SearchFilter
from .serializers import ApartmentSerializer, BlockSerializer, ObjectSerializer
from django_filters.rest_framework import DjangoFilterBackend
from api.paginations import SimplePagePagination
from rest_framework import permissions
from api.permission import IsSuperUser

class ApartmentViewSet(ModelViewSet):
    serializer_class=ApartmentSerializer
    queryset=Apartment.objects.all()
    pagination_class = SimplePagePagination
    permission_classes = [permissions.AllowAny]
    filter_backends = (DjangoFilterBackend, OrderingFilter, SearchFilter)
    filterset_fields = ("rooms_count", "type", "block")
    ordering_fields = ("number", "floor")
    search_fields = ("block__object__name",)


    def get_permissions(self):
        if self.action in ["create","update","partial_update","delete"]:
            return [permissions.IsAdminUser()]
        elif self.action in ["delete"]:
            return [IsSuperUser()]
        return super().get_permissions()

    # def  get_queryset(self):
    #     qs = Apartment.objects.all()
    #     block__number = self.request.query_params.get("block__number")
    #     print(block__number)
    #     qs = qs.filter(block__number=block__number)
    #     return qs
    
    
class BlockViewSet(ModelViewSet):
    serializer_class=BlockSerializer
    queryset=Block.objects.all()
    pagination_class = SimplePagePagination
    permission_classes = [permissions.AllowAny]
    filter_backends = (DjangoFilterBackend, OrderingFilter, SearchFilter)
    filterset_fields = ("number","floors_count","entrance_count","object")
    ordering_fields = ("number","floors_count","entrance_count")
    search_fields = ("object___name",)
    
    def get_permissions(self):
        if self.action in ["create","update","partial_update"]:
            return [permissions.IsAdminUser()]
        elif self.action in ["delete"]:
            return [IsSuperUser()]
        return super().get_permissions()


class ObjectViewSet(ModelViewSet):
    serializer_class=ObjectSerializer
    queryset=Object.objects.all()
    pagination_class = SimplePagePagination
    permission_classes = [permissions.AllowAny,]
    filter_backends = (DjangoFilterBackend, OrderingFilter, SearchFilter)
    filterset_fields = ("name", "address")
    ordering_fields = ("name", "address")
    search_fields = ("name", "description", "address")

    
    def get_permissions(self):
        if self.action in ["create","update","partial_update"]:
            return [permissions.IsAdminUser()]
        elif self.action in ["delete"]:
            return [IsSuperUser()]
        return super().get_permissions()
    