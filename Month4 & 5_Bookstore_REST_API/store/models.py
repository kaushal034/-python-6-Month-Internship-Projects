from django.contrib.auth.models import User
from django.db import models
class Book(models.Model):
    title=models.CharField(max_length=200); authors=models.CharField(max_length=300); genre=models.CharField(max_length=100)
    isbn=models.CharField(max_length=30,unique=True); price=models.DecimalField(max_digits=10,decimal_places=2)
    description=models.TextField(blank=True); stock_quantity=models.PositiveIntegerField(default=0); image_url=models.URLField(blank=True)
    def __str__(self): return self.title
class Order(models.Model):
    STATUS=[("Pending","Pending"),("Shipped","Shipped"),("Delivered","Delivered")]
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name="orders"); status=models.CharField(max_length=20,choices=STATUS,default="Pending")
    payment_status=models.CharField(max_length=30,default="Pending"); created_at=models.DateTimeField(auto_now_add=True)
class OrderItem(models.Model):
    order=models.ForeignKey(Order,on_delete=models.CASCADE,related_name="items"); book=models.ForeignKey(Book,on_delete=models.PROTECT)
    quantity=models.PositiveIntegerField(); price=models.DecimalField(max_digits=10,decimal_places=2)
