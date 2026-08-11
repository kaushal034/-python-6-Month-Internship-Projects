from django.contrib.auth.models import User
from django.db import models
class Item(models.Model):
 name=models.CharField(max_length=160); category=models.CharField(max_length=100); brand=models.CharField(max_length=100,blank=True); price=models.DecimalField(max_digits=10,decimal_places=2); description=models.TextField(blank=True); stock_quantity=models.PositiveIntegerField(default=0); image_url=models.URLField(blank=True); discount=models.DecimalField(max_digits=5,decimal_places=2,default=0); expiry_date=models.DateField(null=True,blank=True)
 def __str__(self): return self.name
class Order(models.Model):
 STATUS=[('Pending','Pending'),('Confirmed','Confirmed'),('Dispatched','Dispatched'),('Delivered','Delivered')]
 user=models.ForeignKey(User,on_delete=models.CASCADE,related_name='grocery_orders'); total_amount=models.DecimalField(max_digits=12,decimal_places=2,default=0); status=models.CharField(max_length=20,choices=STATUS,default='Pending'); payment_method=models.CharField(max_length=40,default='COD'); payment_status=models.CharField(max_length=30,default='Pending'); delivery_address=models.TextField(); created_at=models.DateTimeField(auto_now_add=True)
class OrderItem(models.Model):
 order=models.ForeignKey(Order,on_delete=models.CASCADE,related_name='items'); item=models.ForeignKey(Item,on_delete=models.PROTECT); quantity=models.PositiveIntegerField(); price=models.DecimalField(max_digits=10,decimal_places=2)
