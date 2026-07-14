from django.contrib import admin
from .models import Product, Review, Seller
admin.site.register([Seller, Product, Review])
