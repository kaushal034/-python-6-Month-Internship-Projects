from django.contrib import admin
from .models import Item,Order,OrderItem
admin.site.register([Item,Order,OrderItem])
