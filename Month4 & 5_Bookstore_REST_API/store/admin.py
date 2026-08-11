from django.contrib import admin
from .models import Book,Order,OrderItem
admin.site.register([Book,Order,OrderItem])
