from django.db import models
from django.core.validators import MaxValueValidator,MinValueValidator
import statistics

class Thing(models.Model):
    name = models.CharField(max_length=30)

    def __str__(self):
        return f'{self.name}'

class Person(models.Model):
    first_name = models.CharField(max_length=20,verbose_name='Укажите имю')
    last_name = models.CharField(max_length=20,verbose_name='Укажите фамилию')
    age = models.IntegerField(null=True,verbose_name='Укажите возвраст')
    thing = models.ManyToManyField(Thing,blank=True)

    def __str__(self):
        return f'{self.first_name} - {self.age}'

class Barcode(models.Model):
    thing_choice = models.OneToOneField(Thing, on_delete=models.CASCADE)
    barcode_thing = models.IntegerField(max_length=100,unique=True)

    def __str__(self):
        return f'{self.thing_choice} - {self.barcode_thing}'

class CommentThing(models.Model):
    thing_choice = models.ForeignKey(Thing, on_delete=models.CASCADE, null=True, related_name='reviews')
    descrp = models.TextField(blank=True)
    mark = models.FloatField(default=5.0, validators=[MinValueValidator(1.0), 
                                                      MaxValueValidator(10.0)])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.thing_choice}-{self.mark}'