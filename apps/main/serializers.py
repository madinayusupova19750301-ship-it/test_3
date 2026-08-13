from rest_framework import serializers

from .models import Apartment, Block, Object

# class ApartmentSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Apartment
#         fields ='__all__'

# class BlockSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Block
#         fields ='__all__'

# class ObjectSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Object
#         fields ='__all__'

class ApartmentSerializer(serializers.Serializer):
    number = serializers.IntegerField()
    area = serializers.FloatField()
    floor = serializers.IntegerField()
    rooms_count = serializers.IntegerField()
    deadline = serializers.DateField()
    type = serializers.ChoiceField(choices=Apartment.TYPE_CHOICES)
    block = serializers.PrimaryKeyRelatedField(queryset=Block.objects.all())

    def create(self, validated_data):
        return Apartment.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        instance.number = validated_data.get('number', instance.number)
        instance.area = validated_data.get('area', instance.area)
        instance.floor = validated_data.get('floor', instance.floor)
        instance.rooms_count = validated_data.get('rooms_count', instance.rooms_count)
        instance.deadline = validated_data.get('deadline', instance.deadline)
        instance.type = validated_data.get('type', instance.type)
        instance.block = validated_data.get('block', instance.block)
        instance.save()
        return instance
    

class BlockSerializer(serializers.Serializer):
    number = serializers.IntegerField()
    floors_count = serializers.IntegerField()
    entrance_count = serializers.IntegerField()
    image = serializers.ImageField()
    object = serializers.PrimaryKeyRelatedField(queryset=Object.objects.all())

    
    def create(self, validated_data):
        return Block.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        instance.number = validated_data.get('number', instance.number)
        instance.floors_count = validated_data.get('floors_count', instance.floors_count)
        instance.entrance_count = validated_data.get('entrance_count', instance.entrance_count)
        instance.image = validated_data.get('image', instance.image)
        instance.object = validated_data.get('object', instance.object)
        instance.save()
        return instance


class ObjectSerializer(serializers.Serializer):
    name = serializers.CharField()
    description = serializers.CharField()
    image = serializers.ImageField()
    address = serializers.CharField()

    def create(self, validated_data):
        return Object.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.description = validated_data.get('description', instance.description)
        instance.image = validated_data.get('image', instance.image)
        instance.address = validated_data.get('address', instance.address)
        instance.save()
        return instance