from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Item,Order,OrderItem
class RegisterSerializer(serializers.ModelSerializer):
 password=serializers.CharField(write_only=True)
 class Meta: model=User; fields=['username','email','password']
 def create(self,v): return User.objects.create_user(**v)
class ItemSerializer(serializers.ModelSerializer):
 class Meta: model=Item; fields='__all__'
class OrderItemSerializer(serializers.ModelSerializer):
 name=serializers.CharField(source='item.name',read_only=True)
 class Meta: model=OrderItem; fields=['id','item','name','quantity','price']
class OrderSerializer(serializers.ModelSerializer):
 items=OrderItemSerializer(many=True,read_only=True)
 class Meta: model=Order; fields='__all__'
class CreateOrderSerializer(serializers.Serializer):
 items=serializers.ListField(child=serializers.DictField()); delivery_address=serializers.CharField(); payment_method=serializers.CharField(default='COD')
 def create(self,v):
  o=Order.objects.create(user=self.context['request'].user,delivery_address=v['delivery_address'],payment_method=v.get('payment_method','COD'))
  total=0
  for x in v['items']:
   it=Item.objects.get(pk=x['item_id']); qty=int(x['quantity'])
   if qty<1 or it.stock_quantity<qty: raise serializers.ValidationError(f'Insufficient stock for {it.name}')
   it.stock_quantity-=qty; it.save(); OrderItem.objects.create(order=o,item=it,quantity=qty,price=it.price); total += it.price*qty
  o.total_amount=total; o.save(); return o
