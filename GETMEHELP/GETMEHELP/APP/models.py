from django.contrib.auth.models import User
from django.db import models

# Create your models here.

class Hospital_mechanic_fuel_shop(models.Model):
    name = models.CharField(max_length=300)
    LOGIN = models.ForeignKey(User,on_delete=models.CASCADE)
    email = models.CharField(max_length=300)
    phone = models.CharField(max_length=300)
    proof = models.CharField(max_length=300)
    status = models.CharField(max_length=300)
    type = models.CharField(max_length=300)
    lattitude = models.CharField(max_length=300)
    longitude = models.CharField(max_length=300)


class users(models.Model):
    name = models.CharField(max_length=300)
    LOGIN = models.ForeignKey(User, on_delete=models.CASCADE)
    email = models.CharField(max_length=300)
    phone = models.CharField(max_length=300)
    housename = models.CharField(max_length=300)
    place = models.CharField(max_length=300)
    post = models.CharField(max_length=300)
    pin = models.CharField(max_length=300)



class Review(models.Model):
    MECHANIC_FUEL=models.ForeignKey(Hospital_mechanic_fuel_shop,on_delete=models.CASCADE)
    USER=models.ForeignKey(users,on_delete=models.CASCADE)
    review=models.CharField(max_length=300)
    rating=models.CharField(max_length=300)
    date=models.CharField(max_length=300)

class Emergency_request(models.Model):
    USER=models.ForeignKey(users,on_delete=models.CASCADE)
    date=models.CharField(max_length=300)
    lattitude = models.CharField(max_length=300)
    longitude = models.CharField(max_length=300)
    status = models.CharField(max_length=300)

class Emergency_request_hospital(models.Model):
    EMERGENCY_REQUEST= models.ForeignKey(Emergency_request,on_delete=models.CASCADE)
    hospitl=models.CharField(max_length=300)
    status = models.CharField(max_length=300)

class Requests(models.Model):
    USER = models.ForeignKey(users,on_delete=models.CASCADE)
    date = models.CharField(max_length=300)
    status = models.CharField(max_length=300)
    payment = models.CharField(max_length=300)
    SERVICE_PRICE = models.ForeignKey(User,on_delete=models.CASCADE)

class Fuel_price(models.Model):
    type = models.CharField(max_length=300)
    price = models.CharField(max_length=300)
    date = models.CharField(max_length=300)

class Feedback(models.Model):
    USER =  models.ForeignKey(users,on_delete=models.CASCADE)
    feedback = models.CharField(max_length=300)
    date = models.CharField(max_length=300)


class product(models.Model):
    name = models.CharField(max_length=300)
    photo = models.CharField(max_length=300)

class Product_Stock(models.Model):
    SHOP= models.ForeignKey(Hospital_mechanic_fuel_shop, on_delete=models.CASCADE)
    PRODUCT= models.ForeignKey(product, on_delete=models.CASCADE)
    qty= models.CharField(max_length=300)
    image= models.CharField(max_length=300)
    price= models.CharField(max_length=300)

class product_review(models.Model):
    PRODUCT_STOCK = models.ForeignKey(Product_Stock,on_delete=models.CASCADE)
    USER = models.ForeignKey(User, on_delete=models.CASCADE)
    review = models.CharField(max_length=300)
    rating = models.CharField(max_length=300)
    date = models.CharField(max_length=300)

class Cart(models.Model):
    USER = models.ForeignKey(users, on_delete=models.CASCADE)
    STOCK =  models.ForeignKey(Product_Stock, on_delete=models.CASCADE)
    qty =  models.CharField(max_length=300)


class service_price(models.Model):
    MECHANIC_FUEL = models.ForeignKey(Hospital_mechanic_fuel_shop, on_delete=models.CASCADE)
    details =  models.CharField(max_length=300)
    amount =  models.CharField(max_length=300)




class Chat(models.Model):
    USER=models.ForeignKey(User, on_delete=models.CASCADE)
    MECHANIC_FUEL = models.ForeignKey(Hospital_mechanic_fuel_shop, on_delete=models.CASCADE)
    chat=models.CharField(max_length=300)
    date=models.CharField(max_length=300)
    type=models.CharField(max_length=300)

class Order(models.Model):
    USER = models.ForeignKey(users, on_delete=models.CASCADE)
    SHOP = models.ForeignKey(Hospital_mechanic_fuel_shop, on_delete=models.CASCADE)
    date=models.CharField(max_length=300)
    amount=models.CharField(max_length=300)
    paymentstatus=models.CharField(max_length=300)

class Ordesub(models.Model):
    ORDER=models.ForeignKey(Order, on_delete=models.CASCADE)
    PRODUCTSTOCK=models.ForeignKey(Product_Stock, on_delete=models.CASCADE)
    qty=models.CharField(max_length=300)

class DeliveryUpdates(models.Model):
    date=models.CharField(max_length=300)
    deliverystatus=models.CharField(max_length=300)
    ORDER=models.ForeignKey(Order, on_delete=models.CASCADE)