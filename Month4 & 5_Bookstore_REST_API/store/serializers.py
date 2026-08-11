from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Book,Order,OrderItem
class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True)
    class Meta: model=User; fields=["username","email","password"]
    def create(self,validated_data):
        return User.objects.create_user(**validated_data)
class BookSerializer(serializers.ModelSerializer):
    class Meta: model=Book; fields="__all__"
class OrderItemSerializer(serializers.ModelSerializer):
    title=serializers.CharField(source="book.title",read_only=True)
    class Meta: model=OrderItem; fields=["id","book","title","quantity","price"]
class OrderSerializer(serializers.ModelSerializer):
    items=OrderItemSerializer(many=True,read_only=True)
    user_name=serializers.CharField(source="user.username",read_only=True)
    class Meta: model=Order; fields=["id","user","user_name","status","payment_status","created_at","items"]
class CreateOrderSerializer(serializers.Serializer):
    items=serializers.ListField(child=serializers.DictField())
    payment_status=serializers.CharField(default="Pending")
    def create(self,validated_data):
        order=Order.objects.create(user=self.context["request"].user,payment_status=validated_data.get("payment_status","Pending"))
        for item in validated_data["items"]:
            book=Book.objects.get(pk=item["book_id"])
            qty=int(item["quantity"])
            if qty<1 or book.stock_quantity<qty: raise serializers.ValidationError(f"Insufficient stock for {book.title}")
            book.stock_quantity-=qty; book.save()
            OrderItem.objects.create(order=order,book=book,quantity=qty,price=book.price)
        return order
