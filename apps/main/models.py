from django.db import models

# Create your models here.

class Object(models.Model):
    name = models.CharField(max_length=250, verbose_name = "Название")
    description = models.TextField(verbose_name = "Описание")
    image = models.ImageField(verbose_name = "Изображение")
    address = models.CharField(max_length=200,verbose_name = "Адрес")

    def __str__(self):
        return self.name 
    
    class Meta:
        verbose_name = "Объект"
        verbose_name_plural = "Объекты"


class Block(models.Model):
    number = models.IntegerField(verbose_name ="Номер блока")
    floors_count = models.PositiveBigIntegerField(verbose_name = "Количество этажей")
    entrance_count = models.PositiveBigIntegerField(verbose_name = "Количество Подъездов")
    image = models.ImageField(verbose_name = "Изображение блока")
    object = models.ForeignKey(Object,on_delete=models.PROTECT, related_name='blocks' )

    def __str__(self):
        return f"Блок {self.number} - {self.floors_count} этажей, {self.entrance_count} подъездов"
    
    
    class Meta:
        verbose_name = "Блок"
        verbose_name_plural = "Блоки"
        unique_together = ("object", "number")


class Apartment(models.Model):
    TYPE_CHOICES = (
        ("commercial", "Коммерческий"),
        ("residential", "Жилой"),
        ("penthouse", "Пентхаус"),
    )

    number = models.IntegerField(verbose_name="Номер квартиры")
    area = models.FloatField(verbose_name="Площадь")
    floor = models.IntegerField(verbose_name="Этаж")
    rooms_count = models.IntegerField(verbose_name="Количество комнат")
    deadline = models.DateField(verbose_name="Срок сдачи")
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, verbose_name="Тип квартиры")
    block = models.ForeignKey(Block,on_delete=models.PROTECT,related_name='apartments',null=True)

    class Meta:
        verbose_name = "Квартира"
        verbose_name_plural = "Квартиры"
        unique_together = ("block", "number")

    def __str__(self):
        return f"Квартира {self.number} - {self.area} м², {self.rooms_count} комнат, этаж {self.floor}, срок сдачи {self.deadline}"
