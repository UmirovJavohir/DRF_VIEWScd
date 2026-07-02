from django.db import models

# Create your models here.
class Car(models.Model):
    title = models.CharField(max_length=200)
    price = models.IntegerField()

    def __str__(self):
        return self.title

class Rent(models.Model):
    username = models.CharField(max_length=200)
    car_id = models.ForeignKey(Car,on_delete=models.CASCADE,related_name='rents')
    duration = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property


    def total_price(self):
        return self.duration*self.car_id.price

class Blog(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title





class FIFA(models.Model):
    title = models.CharField(max_length=200)
    team_count=models.IntegerField()
    address=models.CharField(max_length=300)

