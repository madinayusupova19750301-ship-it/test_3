from django.contrib import admin
from .models import Apartment,Block,Object

# Register your models here.

@admin.register(Apartment)
class ApartmentAdmin(admin.ModelAdmin):
    list_display = ('number', 'area', 'floor', 'rooms_count', 'deadline', 'type', )
    list_filter = ('type', 'floor')
    search_fields = ('number',)


@admin.register(Object)
class ObjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'address')
    search_fields = ('number','description')
    

@admin.register(Block)
class BlockAdmin(admin.ModelAdmin):
    list_display = ('number', 'entrance_count', 'floors_count')
    list_filter = ('object',)
    search_fields = ('number',)